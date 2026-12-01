#include <iostream>
#include <string>
#include <algorithm>
#include <limits>

using namespace std;

const int ROWS = 6;
const int COLS = 7;
const int EMPTY = 0;
const int HUMAN = 1;
const int CPU = 2;

int board[ROWS][COLS];

void draw() {
    cout << "\n    ";
    for (int c = 0; c < COLS; c++) cout << c << " ";
    cout << "\n";
    for (int r = 0; r < ROWS; r++) {
        cout << "  | ";
        for (int c = 0; c < COLS; c++) {
            char ch = '.';
            if (board[r][c] == HUMAN) ch = 'X';
            if (board[r][c] == CPU) ch = 'O';
            cout << ch << " ";
        }
        cout << "|\n";
    }
    cout << "  +---------------+\n";
    cout << "  You are X. Drop a disc in a column 0-6.  q quits.\n";
}

bool inCol(int c) {
    return c >= 0 && c < COLS;
}

int lowestOpen(int c) {
    if (!inCol(c)) return -1;
    for (int r = ROWS - 1; r >= 0; r--)
        if (board[r][c] == EMPTY) return r;
    return -1;
}

bool drop(int c, int player) {
    int r = lowestOpen(c);
    if (r < 0) return false;
    board[r][c] = player;
    return true;
}

void undrop(int c) {
    for (int r = 0; r < ROWS; r++)
        if (board[r][c] != EMPTY) {
            board[r][c] = EMPTY;
            return;
        }
}

bool four(int r, int c, int dr, int dc, int player) {
    for (int i = 0; i < 4; i++) {
        int nr = r + dr * i, nc = c + dc * i;
        if (nr < 0 || nc < 0 || nr >= ROWS || nc >= COLS) return false;
        if (board[nr][nc] != player) return false;
    }
    return true;
}

int winner() {
    for (int r = 0; r < ROWS; r++)
        for (int c = 0; c < COLS; c++) {
            int p = board[r][c];
            if (p == EMPTY) continue;
            if (four(r, c, 0, 1, p) || four(r, c, 1, 0, p) ||
                four(r, c, 1, 1, p) || four(r, c, 1, -1, p))
                return p;
        }
    return 0;
}

bool full() {
    for (int c = 0; c < COLS; c++)
        if (board[0][c] == EMPTY) return false;
    return true;
}

int scoreWindow(int cells[4], int player) {
    int other = (player == CPU) ? HUMAN : CPU;
    int mine = 0, opp = 0, blank = 0;
    for (int i = 0; i < 4; i++) {
        if (cells[i] == player) mine++;
        else if (cells[i] == other) opp++;
        else blank++;
    }
    if (mine == 4) return 100000;
    if (mine == 3 && blank == 1) return 50;
    if (mine == 2 && blank == 2) return 5;
    if (opp == 3 && blank == 1) return -40;
    return 0;
}

int evaluate() {
    int w = winner();
    if (w == CPU) return 100000;
    if (w == HUMAN) return -100000;

    int score = 0;
    int window[4];

    for (int r = 0; r < ROWS; r++)
        for (int c = 0; c <= COLS - 4; c++) {
            for (int i = 0; i < 4; i++) window[i] = board[r][c + i];
            score += scoreWindow(window, CPU);
        }
    for (int c = 0; c < COLS; c++)
        for (int r = 0; r <= ROWS - 4; r++) {
            for (int i = 0; i < 4; i++) window[i] = board[r + i][c];
            score += scoreWindow(window, CPU);
        }
    for (int r = 0; r <= ROWS - 4; r++)
        for (int c = 0; c <= COLS - 4; c++) {
            for (int i = 0; i < 4; i++) window[i] = board[r + i][c + i];
            score += scoreWindow(window, CPU);
        }
    for (int r = 0; r <= ROWS - 4; r++)
        for (int c = 3; c < COLS; c++) {
            for (int i = 0; i < 4; i++) window[i] = board[r + i][c - i];
            score += scoreWindow(window, CPU);
        }
    for (int r = 0; r < ROWS; r++)
        if (board[r][COLS / 2] == CPU) score += 3;
    return score;
}

int minimax(int depth, int alpha, int beta, bool cpuTurn) {
    int w = winner();
    if (w == CPU) return 100000 + depth;
    if (w == HUMAN) return -100000 - depth;
    if (full() || depth == 0) return evaluate();

    if (cpuTurn) {
        int best = numeric_limits<int>::min();
        for (int c = 0; c < COLS; c++) {
            if (!drop(c, CPU)) continue;
            best = max(best, minimax(depth - 1, alpha, beta, false));
            undrop(c);
            alpha = max(alpha, best);
            if (alpha >= beta) break;
        }
        return best;
    }

    int best = numeric_limits<int>::max();
    for (int c = 0; c < COLS; c++) {
        if (!drop(c, HUMAN)) continue;
        best = min(best, minimax(depth - 1, alpha, beta, true));
        undrop(c);
        beta = min(beta, best);
        if (alpha >= beta) break;
    }
    return best;
}

int cpuMove() {
    int bestScore = numeric_limits<int>::min();
    int bestCol = 0;
    for (int c = 0; c < COLS; c++) {
        if (!drop(c, CPU)) continue;
        int score = minimax(4, numeric_limits<int>::min(), numeric_limits<int>::max(), false);
        undrop(c);
        if (score > bestScore) {
            bestScore = score;
            bestCol = c;
        }
    }
    return bestCol;
}

int main() {
    cout << "\n  CONNECT FOUR\n";
    while (true) {
        draw();
        if (winner() == HUMAN) {
            cout << "\n  You connected four.\n";
            break;
        }
        if (winner() == CPU) {
            cout << "\n  The computer connected four.\n";
            break;
        }
        if (full()) {
            cout << "\n  Draw. The board is full.\n";
            break;
        }

        cout << "> ";
        string cmd;
        if (!(cin >> cmd)) break;
        if (cmd == "q" || cmd == "Q") break;
        int col;
        try {
            col = stoi(cmd);
        } catch (...) {
            cout << "  Type a column number.\n";
            continue;
        }
        if (!drop(col, HUMAN)) {
            cout << "  That column is full or invalid.\n";
            continue;
        }
        if (!winner() && !full()) {
            int c = cpuMove();
            drop(c, CPU);
            cout << "  Computer drops in column " << c << ".\n";
        }
    }
    return 0;
}
