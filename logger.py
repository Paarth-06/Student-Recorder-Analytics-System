import logging,os
#This file creates a logger

def log(name = "system_logger"):
    logger = logging.getLogger(name)
    if logger.hasHandlers():
        return logger
    logger.setLevel(logging.DEBUG)
    log_format = """
    [%(levelname)s]
    Time    : %(asctime)s
    Message : %(message)s
    Line no : %(lineno)d
    ----------------------------------------
    """
    formatter = logging.Formatter(
        log_format,
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    log_path = os.path.join(os.getcwd(), "system.log")
    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
