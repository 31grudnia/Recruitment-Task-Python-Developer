FROM python:3.14-slim AS builder

RUN pip install --upgrade pip

WORKDIR /counting-islands
