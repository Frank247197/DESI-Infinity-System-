"""DESI Infinity System - ATLAS Logger Engine (v6.2.0).

When you run ATLAS in VS Code, this file prints beautiful, structured 
logs to the terminal so you can see exactly what the AI is doing.
"""
import logging
import sys
VERSION = "6.2.0"

class AtlasLogger:
    @staticmethod
    def setup() -> logging.Logger:
        logger = logging.getLogger("ATLAS")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                '%(asctime)s | ATLAS v6.2.0 | %(levelname)s | %(message)s',
                datefmt='%H:%M:%S'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger

def self_test() -> bool:
    logger = AtlasLogger.setup()
    logger.info("Logger test successful.")
    assert logger.name == "ATLAS"
    print("atlas_logger_engine: OK")
    return True

if __name__ == "__main__": self_test()
