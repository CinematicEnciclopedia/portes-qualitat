# portes-qualitat · small quality gates

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-1.24%2B-00ADD8?logo=go&logoColor=white)

Two small checks I use before I hand over work. Each one is a single file, with no dependencies. Read them before you run them: they are short.

*CA: Dues comprovacions petites que faig servir abans de lliurar una feina.*
*ES: Dos comprobaciones pequeñas que uso antes de entregar un trabajo.*

## What is inside

| File | What it does |
|---|---|
| `porta_accents.py` | Finds text files whose accents were lost by a bad encoding: a BOM, the U+FFFD character, or a `?` between two letters. It ignores URLs. Exit code 1 if a file fails. |
| `porta_pq_tls.go` | Checks whether a website accepts the post-quantum TLS key exchange `X25519MLKEM768`. It only does the TLS handshake. |

## Usage

```
python porta_accents.py file1.txt file2.md
go run porta_pq_tls.go example.com
```

## Example output

`porta_accents.py` on two sample files (one good, one with a broken character):

```
PASS - good.txt
FAIL - bad.txt - U+FFFD: 1
```

Exit code: 1.

`porta_pq_tls.go` prints one line per host, separated by tabs:

```
<host>	PQ_OK (X25519MLKEM768 only, TLS 1.3)
<host>	control X25519 OK
<host>	NO_PQ_OR_ERROR	<error>
```

## Limits

- `porta_accents.py` only catches the common signs of a lost accent. A clean result does not prove that the text is right.
- `porta_pq_tls.go` tests port 443 only. A failure can also be a network error: read the error text.

## License

MIT. See [LICENSE](LICENSE).
