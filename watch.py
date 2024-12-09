import re

def main():
    print(parse(input("HTML: ")))

def parse(html):
    url_match = re.search(r'src="([^"]+)"', html)
    if url_match:
        url = url_match.group(1)
        print(f"{url}")
        if pattern := re.search(r"(http(?:s?)://)(?:www\.)?(yout)(ube)\.com(/embed/)(.+)", url):
            sharable = pattern.group(1) + pattern.group(2) + "." + pattern.group(3) + pattern.group(4) + pattern.group(5)
            print(f"{sharable}")

if __name__ == "__main__":
    main()



