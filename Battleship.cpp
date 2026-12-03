#include <iostream>
#include <string>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <algorithm>

using namespace std;

const int N = 8;
const int SHIPS[] = {4, 3, 3, 2};
const int SHIP_COUNT = 4;

int player[N][N];
int enemy[N][N];
bool playerShot[N][N];
bool enemyShot[N][N];
int playerLeft[5];
int enemyLeft[5];

int huntR = -1, huntC = -1;

bool place(int board[][N], int left[], int id, int len) {
    for (int attempt = 0; attempt < 200; attempt++) {
        bool horizontal = rand() % 2;
        int r = rand() % N;
        int c = rand() % N;
        int dr = horizontal ? 0 : 1;
        int dc = horizontal ? 1 : 0;
        if (r + dr * (len - 1) >= N || c + dc * (len - 1) >= N) continue;
        bool free = true;
        for (int i = 0; i < len; i++)
            if (board[r + dr * i][c + dc * i] != 0) free = false;
        if (!free) continue;
        for (int i = 0; i < len; i++)
            board[r + dr * i][c + dc * i] = id;
        left[id] = len;
        return true;
    }
    return false;
}

void setup(int board[][N], int left[]) {
    for (int i = 0; i < SHIP_COUNT; i++)
        place(board, left, i + 1, SHIPS[i]);
}

void draw(bool showEnemy) {
    cout << "\n     YOU                    ENEMY\n     ";
    for (int c = 0; c < N; c++) cout << c << " ";
    cout << "       ";
    for (int c = 0; c < N; c++) cout << c << " ";
    cout << "\n";
    for (int r = 0; r < N; r++) {
        cout << "  " << r << "  ";
        for (int c = 0; c < N; c++) {
            if (enemyShot[r][c] && player[r][c]) cout << "X ";
            else if (enemyShot[r][c]) cout << "o ";
            else if (player[r][c]) cout << "# ";
            else cout << ". ";
        }
        cout << "   " << r << "  ";
        for (int c = 0; c < N; c++) {
            if (!playerShot[r][c]) cout << ". ";
            else if (enemy[r][c]) cout << "X ";
            else cout << "o ";
        }
        cout << "\n";
    }
    if (showEnemy) {
        cout << "\n  Enemy ships were:\n  ";
        for (int r = 0; r < N; r++) {
            for (int c = 0; c < N; c++)
                cout << (enemy[r][c] ? char('0' + enemy[r][c]) : '.') << " ";
            cout << "\n  ";
        }
    }
}

int shipsAlive(int left[]) {
    int n = 0;
    for (int i = 1; i <= SHIP_COUNT; i++)
        if (left[i] > 0) n++;
    return n;
}

string fireAt(int board[][N], int left[], int r, int c) {
    if (board[r][c] == 0) return "Miss.";
    int id = board[r][c];
    left[id]--;
    if (left[id] == 0) return "Hit, and the ship sinks.";
    return "Hit.";
}

bool parseShot(int& r, int& c) {
    cout << "  Fire row col (0-7), or q: ";
    string a;
    if (!(cin >> a)) return false;
    if (a == "q" || a == "Q") {
        r = -2;
        return true;
    }
    string b;
    if (!(cin >> b)) return false;
    try {
        r = stoi(a);
        c = stoi(b);
    } catch (...) {
        r = -1;
        return true;
    }
    return true;
}

void cpuAim(int& r, int& c) {
    if (huntR >= 0) {
        const int dr[4] = {-1, 1, 0, 0};
        const int dc[4] = {0, 0, -1, 1};
        for (int k = 0; k < 4; k++) {
            int nr = huntR + dr[k], nc = huntC + dc[k];
            if (nr < 0 || nc < 0 || nr >= N || nc >= N) continue;
            if (!enemyShot[nr][nc]) {
                r = nr;
                c = nc;
                return;
            }
        }
        huntR = huntC = -1;
    }
    do {
        r = rand() % N;
        c = rand() % N;
    } while (enemyShot[r][c]);
}

int main() {
    srand((unsigned)time(nullptr));
    setup(player, playerLeft);
    setup(enemy, enemyLeft);

    cout << "\n  BATTLESHIP  8x8\n";
    cout << "  # is your ship. X is a hit. o is a miss.\n";

    while (shipsAlive(playerLeft) && shipsAlive(enemyLeft)) {
        draw(false);
        int r, c;
        if (!parseShot(r, c)) break;
        if (r == -2) break;
        if (r < 0 || c < 0 || r >= N || c >= N || playerShot[r][c]) {
            cout << "  Pick an open cell from 0 to 7.\n";
            continue;
        }
        playerShot[r][c] = true;
        cout << "  " << fireAt(enemy, enemyLeft, r, c) << "\n";
        if (!shipsAlive(enemyLeft)) break;

        int er, ec;
        cpuAim(er, ec);
        enemyShot[er][ec] = true;
        bool hit = player[er][ec] != 0;
        cout << "  Enemy fires at " << er << " " << ec << ". ";
        cout << fireAt(player, playerLeft, er, ec) << "\n";
        if (hit && playerLeft[player[er][ec]] >= 0) huntR = er, huntC = ec;
        if (!hit && huntR == er && huntC == ec) huntR = huntC = -1;
        if (hit && playerLeft[player[er][ec]] == 0) huntR = huntC = -1;
    }

    draw(true);
    if (!shipsAlive(enemyLeft)) cout << "\n  Their fleet is gone.\n";
    else if (!shipsAlive(playerLeft)) cout << "\n  Your fleet is gone.\n";
    return 0;
}
