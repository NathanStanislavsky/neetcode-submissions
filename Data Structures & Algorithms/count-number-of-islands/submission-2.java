class Solution {
    private void bfs(char[][] grid, int startR, int startC, HashSet<Integer> visited) {
        int rows = grid.length;
        int cols = grid[0].length;

        Queue<int[]> queue = new ArrayDeque<>();
        queue.offer(new int[] {startR, startC});
        visited.add(startR * cols + startC);

        int[][] directions = {
            {1, 0},
            {0, 1},
            {-1, 0},
            {0, -1}
        };

        while (!queue.isEmpty()) {
            int[] cell = queue.poll();

            int row = cell[0];
            int col = cell[1];

            for (int[] direction : directions) {
                int newRow = row + direction[0];
                int newCol = col + direction[1];

                if (0 <= newRow &&
                    newRow < rows &&
                    0 <= newCol &&
                    newCol < cols &&
                    grid[newRow][newCol] == '1' &&
                    !visited.contains(newRow * cols + newCol)) {
                        visited.add(newRow * cols + newCol);
                        queue.offer(new int[] {newRow, newCol});
                }
            }
        }
    }

    public int numIslands(char[][] grid) {
        HashSet<Integer> visited = new HashSet<>();

        int rows = grid.length;
        int cols = grid[0].length;

        int numIslands = 0;
        
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == '1' && !visited.contains(r * cols + c)) {
                    numIslands += 1;

                    bfs(grid, r, c, visited);
                }
            }
        }

        return numIslands;
    }
}
