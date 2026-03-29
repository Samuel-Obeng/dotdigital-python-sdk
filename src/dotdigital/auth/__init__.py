"""Authentication modules for the Dotdigital SDK."""

from dotdigital.auth._basic import BasicAuth
from dotdigital.auth._oauth import OAuth2Auth

__all__ = ["BasicAuth", "OAuth2Auth"]
