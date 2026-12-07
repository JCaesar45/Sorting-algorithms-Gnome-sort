# Meridian Atelier

A single-page storefront for a limited-run watchmaker. The page is one self-contained HTML file with its CSS and JavaScript inline. A Python server supplies the catalog and stores waitlist signups, while the TypeScript and Java modules hold the same pricing rule for other services to reuse.

## Product structure

```
meridian/
├── public/index.html      Storefront: HTML + CSS + JS in one file
├── server/server.py       Python HTTP API: /api/products, /api/waitlist
├── src/pricing.ts         Typed pricing module for a front-end build
├── java/PriceEngine.java  Same pricing rule with exact integer math
└── README.md
```

## Run it

```
python3 server/server.py 8000
```

Open http://localhost:8000. Signups append to `waitlist.jsonl`. If the page is opened without the server, the catalog falls back to built-in data and signups are kept in localStorage.

Java: `javac java/PriceEngine.java && java -cp java PriceEngine` prints `8200`.

## Pricing rule

Total = base + case + strap + 150 if engraved. All three implementations must agree.

## References

Fielding, R. T. (2000). *Architectural styles and the design of network-based software architectures* [Doctoral dissertation, University of California, Irvine].

World Wide Web Consortium. (2023). *Web content accessibility guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/

Bringhurst, R. (2012). *The elements of typographic style* (4th ed.). Hartley & Marks.
