#include <stdio.h>

int main() {
    // -------------------------
    // Creating the variables
    // -------------------------
    int appleQuantity;               // Number of apples in inventory
    double applePrice = 1.49;        // Price of apples
    double appleReview;              // Average user review (0.0 to 100.0)
    int appleReviewDisplay;           // Review score for display
    const char appleLocation = 'F';   // Location of apples in store (constant)

    // -------------------------
    // Assigning values
    // -------------------------
    appleQuantity = 23;              // Number of apples in inventory
    appleReview = 82.5;              // Average review

    // -------------------------
    // Casting
    // -------------------------
    appleReviewDisplay = (int) appleReview; // Cast double to int for display

    // -------------------------
    // Displaying information
    // -------------------------
    printf("Grocery Store - Apple Info\n");
    printf("---------------------------\n");
    printf("Quantity in inventory: %d\n", appleQuantity);
    printf("Price per apple: $%.2f\n", applePrice);
    printf("Average review: %.1f\n", appleReview);
    printf("Display review score: %d\n", appleReviewDisplay);
    printf("Location in store: %c\n", appleLocation);

    return 0;
}
