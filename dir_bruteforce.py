import requests
import argparse
from concurrent.futures import ThreadPoolExecutor

def check_path(base_url, path, quiet, output_file):
    url = f"{base_url.rstrip('/')}/{path}"
    try:
        response = requests.get(url, timeout=5)
        status = response.status_code

        if status == 200:
            print(f"[+] 200 Found: {url}")
            with open(output_file, 'a') as f:
                f.write(f"200 Found: {url}\n")

        elif status in [301, 302, 403, 401]:
            print(f"[?] {status} Interesting: {url}")
            with open(output_file, 'a') as f:
                f.write(f"{status} Interesting: {url}\n")

        else:
            if not quiet:
                print(f"[-] {status} Not found: {url}")

    except requests.RequestException as e:
        if not quiet:
            print(f"[!] Error for {url}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Multithreaded Directory Brute Forcer")
    parser.add_argument('--url', required=True, help="Target base URL")
    parser.add_argument('--wordlist', required=True, help="Path to wordlist file")
    parser.add_argument('--output', default='found_dirs.txt', help="Output file path")
    parser.add_argument('--quiet', action='store_true', help="Only print found/interesting")
    parser.add_argument('--threads', type=int, default=10, help="Number of threads")
    args = parser.parse_args()

    with open(args.wordlist, 'r') as f:
        paths = [line.strip() for line in f if line.strip()]

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        for path in paths:
            executor.submit(check_path, args.url, path, args.quiet, args.output)


if __name__ == "__main__":
    main()
