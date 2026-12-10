from cachetools import cached
from omegaconf import OmegaConf, DictConfig
from pathlib import Path

@cached(cache={})
def get_config() -> DictConfig:
    try:
        return OmegaConf.load(config_path())
    except FileNotFoundError:
        config = OmegaConf.load(default_config_path())
        OmegaConf.save(config, config_path())
        return config


def save_config():
    OmegaConf.save(get_config(), config_path())


def config_path() -> Path:
    return Path("./config.yaml").absolute()

def default_config_path() -> Path:
    return Path("./lammlot/default_config.yaml")


@cached(cache={})
def get_secrets():
    path = secrets_path()
    path.parent.mkdir(exist_ok=True)
    path.touch(exist_ok=True)
    secrets = OmegaConf.load(path)
    if secrets:
        return secrets
    else:
        return DictConfig({"lend_engine_token": ""})


def save_secrets():
    OmegaConf.save(get_secrets(), secrets_path())


def secrets_path() -> Path:
    return Path("./secrets.yaml").absolute()
