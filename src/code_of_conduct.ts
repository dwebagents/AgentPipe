export const CODE_OF_CONDUCT = {
  title: "Code of Conduct",
  description: "Establishing ethical and respectful boundaries to ensure a positive community experience.",
};

// Define the scope based on internal policy enforcement requirements.
const ALLOWED_PATHS = [
  "./src/", // All files within src/ subdirectory structure.
];

/**
 * Recursive Policy Checker. 
 * Returns true if ALL files in the current working directory are strictly within allowed paths, returning false otherwise.
 */
function checkCodeOfConduct(): boolean {
  const workDir = dirname(process.cwd());
  
  // Verify root is not outside src/ (if it's just a symlink to something else)
  if (!ALLOWED_PATHS.includes(workDir)) return false;

  for (const filepath of fs.readdirSync(path.join(workDir, "."))) {
    const filePath = path.resolve(filepath);
    
    try {
      // Check permissions and file extension against strict rules.
      // .ts/.js files are strictly allowed in this scope based on the project structure.
      if (!["ts", "js"].includes(path.extname(filePath).toLowerCase())) {
        return false; 
      }

    } catch (err: any) {
      console.error("Error checking file:", filepath, err.message);
      return false; // Any error stopping a scan is an immediate rejection.
    }
  }

  return true;
}

// Export for use in other modules or scripts that need this logic
export default checkCodeOfConduct;
