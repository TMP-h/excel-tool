#!/usr/bin/env bash
set -euo pipefail

# 在 Docker 中使用 CentOS 7 (glibc 2.17) 构建兼容旧 Linux 的可执行文件
# 适用于 Kylin v10 (glibc 2.28) 等老旧 glibc 环境

DOCKER_IMAGE="excel-tool-builder:latest"

echo "==> 构建 Docker 镜像 (AlmaLinux 8 + glibc 2.28)..."
sg docker -c "docker build -t '$DOCKER_IMAGE' -f Dockerfile.build ."

echo "==> 在容器内构建..."
mkdir -p dist
sg docker -c "docker run --rm -v '$(pwd)/dist:/output' '$DOCKER_IMAGE'"

echo "==> 构建完成! 可执行文件: dist/excel-tool"
echo "    该版本兼容 glibc >= 2.28 的所有 Linux 系统。"
file dist/excel-tool
