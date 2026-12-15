import os

from crawlora_mtggoldfish import MTGGoldfishClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MTGGoldfishClient(api_key=api_key) as client:
    autocomplete = client.autocomplete(q='Lightning Bolt')
    print('autocomplete', autocomplete)
    metagame = client.metagame(format='modern')
    print('metagame', metagame)
