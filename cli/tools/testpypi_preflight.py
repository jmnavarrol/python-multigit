import argparse
import base64
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, build_opener
from urllib.request import HTTPPasswordMgrWithDefaultRealm, HTTPBasicAuthHandler

from twine.settings import Settings
from twine import utils


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", default="testpypi")
    parser.add_argument("--version", required=True)
    args = parser.parse_args()

    if args.profile not in ("testpypi", "pypi"):
        print(
            "Pre-flight requires the conventional Twine profile 'testpypi' or 'pypi'.",
            file=sys.stderr,
        )
        return 1

    try:
        settings = Settings(
            repository_name=args.profile,
            repository_url=os.environ.get("TWINE_REPOSITORY_URL"),
            config_file=os.environ.get("TWINE_CONFIG_FILE", utils.DEFAULT_CONFIG_FILE),
            non_interactive=True,
        )
        repository_url = settings.repository_config["repository"]
    except Exception as exc:
        print("Could not resolve Twine profile [{}]: {}".format(args.profile, exc), file=sys.stderr)
        return 1

    parsed = urlparse(repository_url)
    if repository_url == utils.TEST_REPOSITORY:
        root = "{}://{}".format(parsed.scheme, parsed.netloc)
        candidates = [root + "/simple/multigit-lib/"]
    elif repository_url == utils.DEFAULT_REPOSITORY:
        root = "{}://{}".format(parsed.scheme, parsed.netloc)
        candidates = [root + "/simple/multigit-lib/"]
    elif repository_url.rstrip("/").endswith("/legacy"):
        root = repository_url.rstrip("/")[: -len("/legacy")]
        candidates = [root + "/simple/multigit-lib/"]
    else:
        base = repository_url.rstrip("/")
        candidates = [
            base + "/simple/multigit-lib/",
            base.rsplit("/", 1)[0] + "/simple/multigit-lib/",
        ]

    username = settings.repository_config.get("username")
    password = settings.repository_config.get("password")
    opener = build_opener()
    if username and password:
        auth = HTTPPasswordMgrWithDefaultRealm()
        auth.add_password(None, repository_url, username, password)
        opener.add_handler(HTTPBasicAuthHandler(auth))

    headers = {"User-Agent": "python-multigit TestPyPI preflight"}
    checked = []
    for url in candidates:
        checked.append(url)
        request = Request(url, headers=headers)
        try:
            with opener.open(request, timeout=30) as response:
                body = response.read().decode("utf-8", errors="replace")
        except (HTTPError, URLError, TimeoutError):
            continue

        if args.version in body:
            print("Exact library version {} is available for profile [{}]: {}".format(
                args.version,
                args.profile,
                url,
            ))
            return 0

    print(
        "Exact library version {} was not visible through profile [{}]. "
        "Checked: {}".format(args.version, args.profile, ", ".join(checked)),
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
