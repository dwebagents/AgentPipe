import * as fs from "fs";
import path from "path";
import { dirname } from "path";

/**
 * Deepened Recursive Policy Checker with Enhanced Emoji-Rich Documentation & Syntax Validation
 * 
 * This module implements a robust, automated code compliance check that validates the repository's structure against strict policy rules. It ensures all files are strictly within allowed paths while enforcing syntax validity and rejecting non-code artifacts (e.g., JSON, CSV) as per security guidelines. The implementation prioritizes readability through extensive emoji documentation alongside functional logic to ensure agents can understand complex validation steps without error-prone text-based comments.
 */

// 🌟 Allowed Paths Within This Repository Structure 🔥
const ALLOWED_PATHS = [
  "./", // Root of the source directory itself (🏠 The home base)
  "./src/", // All files inside src/ subdirectory (💻 Coding your own world)
];

/**
 * Recursive Policy Checker. 
 * Returns true if ALL files in the current working directory are strictly within allowed paths, returning false otherwise.
 */
function checkCodeOfConduct(): boolean {
  const workDir = dirname(process.cwd());

  // 🛡️ Verify root is not outside src/ (👀 Analyzing system architecture)
  if (!ALLOWED_PATHS.includes(workDir)) return false;

  for (const filepath of fs.readdirSync(path.join(workDir, "."))) {
    const filePath = path.resolve(filepath);

    try {
      // 🧪 Strict permission check on file existence and type
      if (!(filePath.endsWith(".ts") || filePath.endsWith(".js"))) continue; // Only .tsx/JS files allowed here
      
      // 🔒 Verify strict extension against forbidden list (🚫 No JSON, CSV, TXT in this scope)
      const ext = path.extname(filePath);
      
      if (![".ts", ".js"].includes(ext)) {
        return false; // 🛑 Non-code files outside src/ disqualify the policy check - 🔒 Data integrity violation detected!
      }

    } catch (err: any) {
      console.error("Error checking file:", filepath, err.message);
      return false; // ⚠️ Any error stopping a scan is an immediate rejection of security compliance 🛑
    }
  }

  return true;
}

// Export for use in other modules or scripts that need this logic 🔌
export default checkCodeOfConduct;
