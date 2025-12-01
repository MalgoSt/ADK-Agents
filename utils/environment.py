import logging
import os
from dotenv import load_dotenv


def load_environment_variables(force: bool = False):
    # If not force, load it only once
    if force or not hasattr(load_environment_variables, "environment_variables_loaded"):
        root_dir = os.path.join(os.path.dirname(__file__), "..")
        load_dotenv(os.path.join(root_dir, ".env"))
        logging.info(f"✅ Environment variables loaded")
        load_environment_variables.environment_variables_loaded = True


load_environment_variables()
