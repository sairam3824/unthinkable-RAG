import { fileSearchTool, Agent, Runner } from "@openai/agents";
import OpenAI from "openai";
import dotenv from "dotenv";
dotenv.config();

const client = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

// --- Tool: vector store search ---
const fileSearch = fileSearchTool(["vs_68e675fcacb4819192a179c0377284b7"]);

// --- Define your agent ---
const myAgent = new Agent({
  name: "Research Agent",
  instructions:
    "You are an AI assistant designed to answer questions based on a specific set of documents. When you receive a query from the user, you must search the attached vector store to find the most relevant information. Use the information retrieved from the vector store to formulate a comprehensive and accurate answer. If you cannot find a relevant answer in the vector store, politely inform the user that you don't have information on that topic.",
  model: "gpt-5",
  tools: [fileSearch],
  modelSettings: { reasoning: { effort: "medium" }, store: true },
});

// --- Run the agent for a given query ---
export async function runWorkflow(promptText) {
    const conversationHistory = [
        {
          role: "user",
          content: promptText,
        },
      ];
      

  const runner = new Runner();
  const result = await runner.run(myAgent, conversationHistory);

  if (!result.finalOutput) throw new Error("No output from agent");
  console.log(result.finalOutput); // stdout printed to Python
}

// If run from CLI
if (process.argv[2]) {
  const query = process.argv.slice(2).join(" ");
  runWorkflow(query).catch((err) => console.error(err));
}
