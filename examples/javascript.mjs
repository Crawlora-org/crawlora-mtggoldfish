import { MTGGoldfishClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MTGGoldfishClient({ apiKey });

  const autocomplete = await client.autocomplete({ q: "Lightning Bolt" });
  console.log("autocomplete", autocomplete);
  const metagame = await client.metagame({ format: "modern" });
  console.log("metagame", metagame);
