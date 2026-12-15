import { MTGGoldfishClient } from "../src/index.js";

const client = new MTGGoldfishClient({ apiKey: "test-key" });
void client.archetype({"archetype": "sample"});
void client.request("mtggoldfish-archetype", {"archetype": "sample"});
const streamResponse: Promise<Response> = client.request("mtggoldfish-archetype", {"archetype": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("mtggoldfish-archetype", {"archetype": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.archetype({"archetype": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("mtggoldfish-archetype", {"archetype": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("mtggoldfish-archetype", {"archetype": "sample"}, { responseType: "text" });
void rawText;


void client.deckSearch();
void client.request("mtggoldfish-deck-search");
// @ts-expect-error The selected operation requires its documented params.
void client.archetype();
