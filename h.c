#include <stdio.h>

int main() {
    int N;
    double A[100][100];
    double C[100];
    int i, j;

    // 1. Условие
    printf("Programa za obrabotka na dvumeren masiv A[N][N]\n");
    printf("Elementite sa realni chisla v intervala [-1000; 1000]\n\n");

    // 2. Автор
    printf("Avtor: Nikita Gaber\n\n");

    // 3. Въвеждане на N
    printf("Vuvedi razmer N: ");
    scanf("%d", &N);

    // 4. Въвеждане на масива A
    printf("\nVuvedi elementite na masiva A:\n");
    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            scanf("%lf", &A[i][j]);
        }
    }

    // 5. Отпечатване на масива A
    printf("\nMasiv A:\n");
    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            printf("%8.2lf ", A[i][j]);
        }
        printf("\n");
    }

    // 6. Образуване на масив C
    for (i = 0; i < N; i++) {
        C[i] = 0;
        for (j = 0; j < N; j++) {
            C[i] += A[i][j];
        }
    }

    // Отпечатване на C преди сортиране
    printf("\nMasiv C (sumi na redove):\n");
    for (i = 0; i < N; i++) {
        printf("%.2lf ", C[i]);
    }

    // 7. Сортиране на C по големина (Bubble Sort)
    for (i = 0; i < N - 1; i++) {
        for (j = 0; j < N - i - 1; j++) {
            if (C[j] > C[j + 1]) {
                double temp = C[j];
                C[j] = C[j + 1];
                C[j + 1] = temp;
            }
        }
    }

    // 8. Отпечатване след сортиране
    printf("\n\nMasiv C sled sortirane:\n");
    for (i = 0; i < N; i++) {
        printf("%.2lf ", C[i]);
    }

    return 0;
}