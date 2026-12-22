import ipaddress
import socket
from urllib.parse import urlparse
import httpx

def _is_safe_url(url: str) -> bool:
    """
    Vérifie si l'URL est sûre et ne pointe pas vers une adresse locale, privée ou de boucle locale.
    Protège contre les attaques SSRF (Server-Side Request Forgery).
    """
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return False

        hostname = parsed.hostname
        if not hostname:
            return False

        # Vérification si le hostname est explicitement 'localhost' ou similaire
        if hostname.lower() in ("localhost", "ip6-localhost", "ip6-loopback"):
            return False

        # Résolution DNS pour vérifier l'adresse IP cible
        addr_info = socket.getaddrinfo(hostname, None)
        for _, _, _, _, sockaddr in addr_info:
            ip_str = sockaddr[0]
            ip_obj = ipaddress.ip_address(ip_str)

            # Bloquer les adresses privées, de boucle, lien-local, multicast, etc.
            if (
                ip_obj.is_private
                or ip_obj.is_loopback
                or ip_obj.is_link_local
                or ip_obj.is_multicast
                or ip_obj.is_unspecified
            ):
                return False

        return True
    except Exception:
        return False

def fetch_page_md(url: str) -> str:
    """
    Récupère le contenu d'une page Web via httpx avec un timeout de 10 secondes
    et bloque strictement les URL locales/privées (protection SSRF).

    Args:
        url: L'URL HTTP ou HTTPS de la page à récupérer.

    Returns:
        Le contenu textuel de la page récupérée.

    Raises:
        ValueError: Si l'URL n'est pas sécurisée ou invalide.
        httpx.HTTPError: En cas d'erreur lors de la requête HTTP.
    """
    if not _is_safe_url(url):
        raise ValueError(f"Accès refusé : l'URL '{url}' pointe vers une adresse locale, privée ou non autorisée.")

    with httpx.Client(timeout=10.0, follow_redirects=True) as client:
        # Vérification des redirections éventuelles vers des IP non sécurisées
        response = client.get(url)
        
        # Vérifier si l'URL finale après redirection est toujours sûre
        if str(response.url) != url and not _is_safe_url(str(response.url)):
            raise ValueError(f"Accès refusé : la redirection vers '{response.url}' pointe vers une adresse non autorisée.")

        response.raise_for_status()
        return response.text
