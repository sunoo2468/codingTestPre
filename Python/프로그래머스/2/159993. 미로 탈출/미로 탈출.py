from collections import deque

def solution(maps):
    n = len(maps)
    m = len(maps[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    positions = {}

    for i in range(n):
        for j in range(m):
            if maps[i][j] in "SLE":
                positions[maps[i][j]] = (i, j)

    def bfs(start, end):
        queue = deque([(start[0], start[1], 0)])
        visited = [[False] * m for _ in range(n)]
        visited[start[0]][start[1]] = True

        while queue:
            x, y, dist = queue.popleft()

            if (x, y) == end:
                return dist

            for dx, dy in directions:
                nx = x + dx
                ny = y + dy

                if 0 <= nx < n and 0 <= ny < m:
                    if maps[nx][ny] != 'X' and not visited[nx][ny]:
                        visited[nx][ny] = True
                        queue.append((nx, ny, dist + 1))

        return -1

    first = bfs(positions['S'], positions['L'])

    if first == -1:
        return -1

    second = bfs(positions['L'], positions['E'])

    if second == -1:
        return -1

    return first + second