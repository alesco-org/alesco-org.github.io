#!/bin/bash

cd "$(dirname "$0")"
docker build -t alesco .
docker run -it --rm -p 4000:4000 -v "$PWD":/workspace alesco
