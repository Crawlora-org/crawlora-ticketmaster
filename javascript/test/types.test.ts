import { TicketmasterClient } from "../src/index.js";

const client = new TicketmasterClient({ apiKey: "test-key" });
void client.attraction({"id": "sample"});
void client.request("ticketmaster-attraction", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("ticketmaster-attraction", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("ticketmaster-attraction", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.attraction({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("ticketmaster-attraction", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("ticketmaster-attraction", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.discoverCategories();
void client.request("ticketmaster-discover-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.attraction();
