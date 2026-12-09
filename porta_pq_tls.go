// porta_pq_tls - check whether a website accepts a post-quantum TLS key exchange.
//
// Usage: go run porta_pq_tls.go example.com [other.host ...]
//
// For each host it opens a TLS 1.3 connection on port 443 that offers ONLY
// the hybrid post-quantum group X25519MLKEM768. If the handshake works, the
// server supports it. Then it opens a control connection with classic X25519.
// It sends no data: it only does the TLS handshake and closes.
// Needs Go 1.24 or newer (crypto/tls.X25519MLKEM768). MIT License.
package main

import (
	"crypto/tls"
	"fmt"
	"net"
	"os"
	"time"
)

func main() {
	for _, h := range os.Args[1:] {
		d := &net.Dialer{Timeout: 10 * time.Second}
		c, err := tls.DialWithDialer(d, "tcp", h+":443", &tls.Config{ServerName: h, CurvePreferences: []tls.CurveID{tls.X25519MLKEM768}, MinVersion: tls.VersionTLS13})
		if err != nil {
			fmt.Printf("%s\tNO_PQ_OR_ERROR\t%v\n", h, err)
			continue
		}
		fmt.Printf("%s\tPQ_OK (X25519MLKEM768 only, TLS 1.3)\n", h)
		c.Close()
		c2, err := tls.DialWithDialer(d, "tcp", h+":443", &tls.Config{ServerName: h, CurvePreferences: []tls.CurveID{tls.X25519}})
		if err == nil {
			fmt.Printf("%s\tcontrol X25519 OK\n", h)
			c2.Close()
		}
	}
}
