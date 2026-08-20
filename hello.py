# -*- coding: utf-8 -*-
"""Hello World 示例程序(含日志/参数/错误处理)"""
import argparse
import logging
import sys
from datetime import datetime


def build_greeting(name: str, repeat: int = 1) -> list[str]:
    """生成问候语列表(核心函数, 可测试)"""
    if not name or not name.strip():
        raise ValueError("名字不能为空")
    if repeat < 1:
        raise ValueError("repeat 必须 >= 1")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return [f"Hello, {name}! (第{i + 1}次问候, 时间: {now})" for i in range(repeat)]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Hello World 示例程序")
    parser.add_argument("name", nargs="?", default="World", help="要问候的名字")
    parser.add_argument("--repeat", type=int, default=1, help="重复次数")
    parser.add_argument("--log-level", default="INFO",
                        choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    args = parser.parse_args(argv)

    logging.basicConfig(level=getattr(logging, args.log_level),
                        format="%(asctime)s [%(levelname)s] %(message)s")
    log = logging.getLogger("hello")

    try:
        lines = build_greeting(args.name, args.repeat)
    except ValueError as e:
        log.error("参数错误: %s", e)
        return 1

    for line in lines:
        print(line)
    log.info("共输出 %d 条问候", len(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
