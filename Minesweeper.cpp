#include <iostream>
#include <cstdlib>
#include <ctime>
#include <string>

using namespace std;

const int H = 8;
const int W = 8;
const int MINES = 10;

bool mine[H][W];
bool openCell[H][W];
bool flag[H][W];
bool alive = true;
bool placed = false;
int opened = 0;

void clearInput() {
    cin.clear();
    cin.ignore(10000, '\n');
}

int countNear(int r, int c) {
    int n = 0;
    for (int dr = -1; dr <= 1; dr++)
        for (int dc = -1; dc <= 1; dc++) {
            int nr = r + dr, nc = c + dc;
            if (nr < 0 || nc < 0 || nr >= H || nc >= W) continue;
            if (mine[nr][nc]) n++;
        }
    return n;
}

void placeMines(int safeR, int safeC) {
    int left = MINES;
    while (left > 0) {
        int r = rand() % H;
        int c = rand() % W;
        if (mine[r][c]) continue;
        if (abs(r - safeR) <= 1 && abs(c - safeC) <= 1) continue;
        mine[r][c] = true;
        left--;
    }
    placed = true;
}

void flood(int r, int c) {
    if (r < 0 || c < 0 || r >= H || c >= W) return;
    if (openCell[r][c] || flag[r][c]) return;
    openCell[r][c] = true;
    opened++;
    if (countNear(r, c) != 0) return;
    for (int dr = -1; dr <= 1; dr++)
        for (int dc = -1; dc <= 1; dc++)
            if (dr || dc) flood(r + dr, c + dc);
}

void draw(bool showMines) {
    cout << "\n     ";
    for (int c = 0; c < W; c++) cout << c << " ";
    cout << "\n";
    for (int r = 0; r < H; r++) {
        cout << "  " << r << "  ";
        for (int c = 0; c < W; c++) {
            if (showMines && mine[r][c]) cout << "* ";
            else if (flag[r][c] && !openCell[r][c]) cout << "F ";
            else if (!openCell[r][c]) cout << "# ";
            else {
                int n = countNear(r, c);
                if (n == 0) cout << ". ";
                else cout << n << " ";
            }
        }
        cout << "\n";
    }
    cout << "\n  r row col   reveal\n";
    cout << "  f row col   flag\n";
    cout << "  q           quit\n";
}

bool won() {
    return opened == H * W - MINES;
}

int main() {
    srand((unsigned)time(nullptr));
    cout << "\n  MINESWEEPER  " << W << "x" << H << "  mines " << MINES << "\n";
    cout << "  The first reveal is never a mine.\n";

    while (alive && !won()) {
        draw(false);
        cout << "> ";
        string cmd;
        if (!(cin >> cmd)) break;
        if (cmd == "q") break;
        if (cmd != "r" && cmd != "f") {
            cout << "  Commands are r, f, or q.\n";
            clearInput();
            continue;
        }
        int r, c;
        if (!(cin >> r >> c) || r < 0 || c < 0 || r >= H || c >= W) {
            cout << "  Row and column must be 0 to " << (H - 1) << ".\n";
            clearInput();
            continue;
        }
        if (cmd == "f") {
            if (!openCell[r][c]) flag[r][c] = !flag[r][c];
            continue;
        }
        if (flag[r][c] || openCell[r][c]) continue;
        if (!placed) placeMines(r, c);
        if (mine[r][c]) {
            alive = false;
            draw(true);
            cout << "\n  Mine. That cell was " << r << " " << c << ".\n";
            break;
        }
        flood(r, c);
    }
    if (won()) {
        draw(true);
        cout << "\n  Cleared. Every safe cell is open.\n";
    }
    return 0;
}
