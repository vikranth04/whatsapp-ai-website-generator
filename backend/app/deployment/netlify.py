import subprocess
import os
import re
from app.utils.logger import logger
from app.config.settings import settings

def deploy_to_netlify(site_dir: str) -> str:
    """
    Final, most robust Netlify deployment strategy for Windows.
    Bypasses permission and shell errors.
    """
    abs_site_dir = os.path.abspath(site_dir)
    logger.info(f"🚀 STARTING CLOUD DEPLOY: {abs_site_dir}")

    token = settings.NETLIFY_AUTH_TOKEN
    if not token or len(token) < 10:
        logger.error("❌ ERROR: Netlify Token missing in .env")
        return ""

    try:
        env = os.environ.copy()
        env["NETLIFY_AUTH_TOKEN"] = token

        # Windows-specific shell execution
        # We use --prod to make it live and --yes to skip all prompts
        # We let Netlify pick the name to avoid 'Forbidden' errors
        command = 'cmd /c "npx --yes netlify-cli deploy --dir=. --prod"'

        logger.info("Executing Netlify Command...")
        result = subprocess.run(
            command,
            cwd=abs_site_dir,
            env=env,
            shell=True,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )

        output = result.stdout + "\n" + result.stderr

        # Look for the .netlify.app link
        url_match = re.search(r"https://[a-zA-Z0-9-]+\.netlify\.app", output)

        if url_match:
            live_url = url_match.group(0)
            logger.info(f"✅ DEPLOYMENT SUCCESS: {live_url}")
            return live_url

        # DETAILED ERROR LOGGING
        logger.error("❌ CLOUD DEPLOY FAILED")
        if "Forbidden" in output:
            logger.error("REASON: Access Forbidden. Check your Netlify Token.")
        elif "JSONHTTPError: 401" in output:
            logger.error("REASON: Unauthorized. Token is invalid.")
        else:
            logger.error(f"DEBUG OUTPUT: {output[:1000]}")

        return ""

    except Exception as e:
        logger.error(f"❌ UNEXPECTED ERROR: {str(e)}")
        return ""
