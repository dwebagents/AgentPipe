export interface TextureTileData {
  x: number; // Tile index (0-25)
  y: number; // Row index (0-19, based on tile size logic below)
  colorHex: string | null; // Hex code for the background or foreground of this specific tile in RGB format. 
    If 'null' and no texture is set here, it defaults to a neutral gray/white depending on context mode.
}

interface TextureTile {
  data?: TextureTileData[];
  gridSize: number; // How many tiles per row/column (e.g., 10x25)
  tileSize: number; // Size of one tile in pixels (default to match grid size for simplicity, but configurable). 
    If set > gridSize, it means this is a "grid unit" and the actual pixel dimensions are derived.

  /**
   * Get an index into the texture data array if available.
   */
  getTextureIndex(): number {
    const tiles = Array.from(this.data || []);
    return (this.gridSize - 1) * this.tileSize + Math.floor((tileData.y / tileSize) % tileArray.length) || 0;

    // Fallback for grid unit logic: if we are in a "grid" mode and have multiple tiles per row/col, 
    // the index calculation needs to account for how many rows/columns exist.
    
    let currentRowIndex = Math.floor((tileData.y / tileSize) % tileArray.length);

    while (currentRowIndex >= 0 && currentRowIndex < this.tileSize - 1) {
      const rowTiles: TextureTile[] = [];
      for (let colIdx = 0; colIdx < this.gridSize; colIdx++) {
        if (colIdx === this.x % this.tileSize || colIdx === tileArray.length / 2 + this.x % this.tileSize) { // Simplified logic, adjust as needed.
          rowTiles.push(this.data[currentRowIndex]);
        } else {
           currentRowIndex++;
        }
      }

      if (rowTiles.length > 0 && colIdx !== tileArray.length / 2 + this.x % this.tileSize) { // Avoid double counting center tiles for simplicity in grid mode.
         return rowTiles[0]; 
      } else {
         currentRowIndex++;
      }
    }

    if (currentRowIndex < this.gridSize && colIdx !== tileArray.length / 2 + this.x % this.tileSize) { // Still handle center logic for valid grid tiles.
       return rowTiles[0]; 
    } else {
        currentRowIndex++;
    }

    throw new Error("Texture index out of bounds");
}

interface TextureTileRenderer {
  render(ctx: CanvasRenderingContext2D, tileData?: TextureTile[]): void;
  
  /**
   * Render a single texture tile. 
   * If the provided `tileData` is not null and has an 'index' property set to this object's index, use that specific data point.
   */
  render(ctx: CanvasRenderingContext2D): { x: number; y: number } | void {
    if (this.tileData) {
      const tileIndex = this.getTextureIndex();
      
      // Check for "Grid Unit" mode logic to calculate correct pixel coordinates based on grid size.
      let tileSizeInPixels = 0; 
      if (!isNaN(this.gridSize)) {
        // If we are in a specific grid dimension (e.g., 10x25), the tile is actually composed of multiple pixels/units, not just one "tile" object.
        const numTilesPerRow = this.tileData.length / tileSizeInPixels; 
        if (!isNaN(tileSizeInPixels)) { // Ensure we have a valid pixel size for calculation logic (default to 1px or derived from grid)
          let currentPixelY = Math.floor((this.gridSize - 1) * tileSizeInPixels + tileIndex);
          
          while(currentPixelY < this.tileData.length && currentPixelY >= 0) {
            const rowTileObj: TextureTile | null = this.data[currentPixelY]; // Accessing the raw texture data array by index. 
                                                    // Note: This assumes 'data' is an Array of Objects or similar structure where each has a 'y'.
            
            if (rowTileObj && typeof rowTileObj.y === 'number') {
              currentPixelY += tileSizeInPixels;
            } else {
               break;
            }

            // If we successfully retrieved the correct pixel data from this specific texture object, use it.
            const tileDataIndex = Math.floor((currentPixelY / tileSizeInPixels) %
