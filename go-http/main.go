package main

import (
	"fmt"
	"log"
	"net/http"
	"os"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		log.Println(r.Method, r.URL.Path)
		w.Header().Set("Content-Type", "text/plain; charset=utf-8")
		fmt.Fprintf(w, "Hello from Go\nMESSAGE=%s\n", os.Getenv("MESSAGE"))
	})
	http.HandleFunc("/crash", func(http.ResponseWriter, *http.Request) {
		log.Fatal("crash requested") // exits with code 1
	})

	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	log.Println("listening on port", port)
	log.Fatal(http.ListenAndServe(":"+port, nil))
}
