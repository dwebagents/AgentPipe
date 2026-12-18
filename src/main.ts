/**
 * Main entry point for contributors page generation logic.
 */

import { generateContributorsPage } from "./contributor_generator.js";

const gooseImages = require("./assets/goose.png"); // Placeholder image path (replace with actual file)

// Generate the HTML content structure and inject images into it via a simple DOM injection approach 
// to ensure all required attributes are present while keeping code clean.
generateContributorsPage(gooseImages);

console.log("Contribution page generated successfully.");
