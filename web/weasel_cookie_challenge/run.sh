#!/usr/bin/env bash
set -e

IMAGE=weasel_ctf:latest
CONTAINER=weasel_ctf

docker build -t $IMAGE .
docker run --rm -p 5000:5000 --name $CONTAINER $IMAGE
