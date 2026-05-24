import subprocess
import os
import re
from src.utils.logger import logger

def deploy_to_netlify(site_dir: str) -> str:
    """
    Random-Name Deployment: The most stable way to get a blue link on Windows.
    """
    abs_site_dir = os.path.abspath(site_dir)
    logger.info(f"🚀 CLOUD UPLOAD START: {abs_site_dir}")

    token = os.getenv("NETLIFY_AUTH_TOKEN")
    if not token: return ""

    try:
        env = os.environ.copy()
        env["NETLIFY_AUTH_TOKEN"] = token

        # We REMOVE --name. Netlify will automatically create a unique random URL.
        # This is the ONLY way to guarantee no 'Forbidden' or 'Taken' errors.
        command = 'cmd /c "npx --yes netlify-cli deploy --dir=. --prod"'

        result = subprocess.run(
            command,
            cwd=abs_site_dir, env=env,
            shell=True, capture_output=True, text=True, encoding='utf-8', errors='replace'
        )

        output = result.stdout + "\n" + result.stderr
        url_match = re.search(r"https://[a-zA-Z0-9-]+\.netlify\.app", output)

        if url_match:
            live_url = url_match.group(0)
            logger.info(f"✅ REAL CLOUD LINK: {live_url}")
            return live_url

        logger.error(f"❌ Deploy failed. CLI Output: {output[:300]}")
        return ""

    except Exception as e:
        logger.error(f"❌ Deploy Exception: {str(e)}")
        return ""
