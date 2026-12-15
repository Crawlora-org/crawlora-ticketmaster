import { TicketmasterClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TicketmasterClient({ apiKey });

  const searchEvents = await client.searchEvents({ q: "basketball" });
  console.log("searchEvents", searchEvents);
  const discoverCategories = await client.discoverCategories({  });
  console.log("discoverCategories", discoverCategories);
