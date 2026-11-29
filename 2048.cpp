#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <iomanip>

using namespace std;

const int N = 4;

int grid[N][N];
int score = 0;

void addTile() {
    vector<pair<int, int>> empty;
    for (int r = 0; r < N; r++)
        for (int c = 0; c < N; c++)
            if (grid[r][c] == 0)
                empty.push_back({r, c});
    if (empty.empty()) return;
    auto cell = empty[rand() % empty.size()];
    grid[cell.first][cell.second] = (rand() % 10 == 0) ? 4 : 2;
}

void draw() {
    cout << "\n  2048        score " << score << "\n\n";
    for (int r = 0; r < N; r++) {
        cout << "  ";
        for (int c = 0; c < N; c++) {
            if (grid[r][c] == 0) cout << setw(5) << ".";
            else cout << setw(5) << grid[r][c];
        }
        cout << "\n";
    }
    cout << "\n  wasd to slide, q to quit\n";
}

bool slideLeft(int line[N]) {
    int compact[N] = {0, 0, 0, 0};
    int n = 0;
    bool moved = false;

    for (int i = 0; i < N; i++)
        if (line[i] != 0)
            compact[n++] = line[i];

    for (int i = 0; i + 1 < n; i++) {
        if (compact[i] != 0 && compact[i] == compact[i + 1]) {
            compact[i] *= 2;
            score += compact[i];
            compact[i + 1] = 0;
            i++;
        }
    }

    int merged[N] = {0, 0, 0, 0};
    n = 0;
    for (int i = 0; i < N; i++)
        if (compact[i] != 0)
            merged[n++] = compact[i];

    for (int i = 0; i < N; i++) {
        if (line[i] != merged[i]) moved = true;
        line[i] = merged[i];
    }
    return moved;
}

bool moveLeft() {
    bool moved = false;
    for (int r = 0; r < N; r++)
        moved = slideLeft(grid[r]) || moved;
    return moved;
}

bool moveRight() {
    bool moved = false;
    for (int r = 0; r < N; r++) {
        int line[N];
        for (int c = 0; c < N; c++) line[c] = grid[r][N - 1 - c];
        if (slideLeft(line)) moved = true;
        for (int c = 0; c < N; c++) grid[r][N - 1 - c] = line[c];
    }
    return moved;
}

bool moveUp() {
    bool moved = false;
    for (int c = 0; c < N; c++) {
        int line[N];
        for (int r = 0; r < N; r++) line[r] = grid[r][c];
        if (slideLeft(line)) moved = true;
        for (int r = 0; r < N; r++) grid[r][c] = line[r];
    }
    return moved;
}

bool moveDown() {
    bool moved = false;
    for (int c = 0; c < N; c++) {
        int line[N];
        for (int r = 0; r < N; r++) line[r] = grid[N - 1 - r][c];
        if (slideLeft(line)) moved = true;
        for (int r = 0; r < N; r++) grid[N - 1 - r][c] = line[r];
    }
    return moved;
}

bool hasWon() {
    for (int r = 0; r < N; r++)
        for (int c = 0; c < N; c++)
            if (grid[r][c] >= 2048) return true;
    return false;
}

bool canMove() {
    for (int r = 0; r < N; r++)
        for (int c = 0; c < N; c++) {
            if (grid[r][c] == 0) return true;
            if (c + 1 < N && grid[r][c] == grid[r][c + 1]) return true;
            if (r + 1 < N && grid[r][c] == grid[r + 1][c]) return true;
        }
    return false;
}

int main() {
    srand((unsigned)time(nullptr));
    addTile();
    addTile();

    while (true) {
        draw();
        if (hasWon()) {
            cout << "\n  You made 2048.\n";
            break;
        }
        if (!canMove()) {
            cout << "\n  No moves left. Score: " << score << "\n";
            break;
        }

        cout << "> ";
        char key;
        if (!(cin >> key)) break;
        bool moved = false;
        if (key == 'a' || key == 'A') moved = moveLeft();
        else if (key == 'd' || key == 'D') moved = moveRight();
        else if (key == 'w' || key == 'W') moved = moveUp();
        else if (key == 's' || key == 'S') moved = moveDown();
        else if (key == 'q' || key == 'Q') break;
        else {
            cout << "  Use w a s d.\n";
            continue;
        }
        if (moved) addTile();
    }
    return 0;
}
