#!/usr/bin/env python3

import logging


logger = logging.getLogger()

level = logger.getEffectiveLevel()  # default is 30

print(logging.getLevelName(level))

logger.setLevel(logging.DEBUG)

logging.debug("this is debug")
