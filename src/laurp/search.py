import json
import urllib.parse
import urllib.request
import urllib.error

AUR_RPC = "https://aur.archlinux.org/rpc/v5/search"

def search(packages: list[str]) -> None:
    for package in packages:
        params = urllib.parse.urlencode({
            "by": "name-desc",
            "arg": package
        })
        url = f"{AUR_RPC}?{params}"
        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": "laurp/1.0"}
            )
            with urllib.request.urlopen(request, timeout=10) as response:
                data = json.loads(response.read().decode("utf-8"))
            results = data.get("results", [])
            if not results:
                print(f"\033[1;31mE\033[0m: No results for {package}")
                continue
            for result in results:
                name = result.get("Name", "Unknown")
                version = result.get("Version", "Unknown")
                description = result.get("Description") or "No description"
                print(f"\033[1;32m+\033[0m {name} ({version})")
                print(f"  {description}")
                print(f"  https://aur.archlinux.org/packages/{name}")
        except urllib.error.URLError as error:
            print(f"\033[1;31mE\033[0m: Network error: {error}")
        except (json.JSONDecodeError, TimeoutError) as error:
            print(f"\033[1;31mE\033[0m: Search failed: {error}")