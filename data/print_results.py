#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
#
# PROGRAMMER: Karthick S
# DATE CREATED: 28/08/2026
# REVISED DATE:
# PURPOSE: Create a function print_results that prints the results statistics
#          from the results statistics dictionary (results_stats_dic). It
#          should also allow the user to print incorrectly classified dogs
#          and incorrectly classified dog breeds.
#
##

# TODO 6: Define print_results function
def print_results(results_dic, results_stats_dic, model,
                  print_incorrect_dogs=False,
                  print_incorrect_breed=False):
    """
    Prints summary results on the classification and then prints incorrectly
    classified dogs and incorrectly classified dog breeds if requested.

    Parameters:
      results_dic - Dictionary containing image classification results.
      results_stats_dic - Dictionary containing classification statistics.
      model - CNN model architecture used.
      print_incorrect_dogs - True prints incorrectly classified dog images.
      print_incorrect_breed - True prints incorrectly classified dog breeds.

    Returns:
      None
    """

    # Print model architecture
    print("\n\n*** Results Summary for CNN Model Architecture", model, "***")

    # Print number of images
    print("Number of Images:", results_stats_dic['n_images'])

    # Print number of dog images
    print("Number of Dog Images:", results_stats_dic['n_dogs_img'])

    # Print number of non-dog images
    print("Number of Non-Dog Images:", results_stats_dic['n_notdogs_img'])

    # Print percentage of correct matches
    print("Percentage of Correctly Classified Images:",
          results_stats_dic['pct_match'])

    # Print percentage of correctly classified dogs
    print("Percentage of Correctly Classified Dogs:",
          results_stats_dic['pct_correct_dogs'])

    # Print percentage of correctly classified dog breeds
    print("Percentage of Correctly Classified Dog Breeds:",
          results_stats_dic['pct_correct_breed'])

    # Print percentage of correctly classified non-dogs
    print("Percentage of Correctly Classified Non-Dogs:",
          results_stats_dic['pct_correct_notdogs'])

    # Print incorrectly classified dogs if requested
    if print_incorrect_dogs:

        print("\n*** Incorrectly Classified Dogs:")

        for key in results_dic:

            # Actual image is a dog, but classifier says it is not a dog
            if results_dic[key][3] == 1 and results_dic[key][4] == 0:

                print("Pet Image:", key)
                print("  Actual Label:", results_dic[key][0])
                print("  Classifier Label:", results_dic[key][1])

    # Print incorrectly classified dog breeds if requested
    if print_incorrect_breed:

        print("\n*** Incorrectly Classified Dog Breeds:")

        for key in results_dic:

            # Actual image is a dog and classifier classified it as a dog,
            # but the breed was incorrect
            if results_dic[key][3] == 1 and results_dic[key][2] == 0:

                print("Pet Image:", key)
                print("  Actual Label:", results_dic[key][0])
                print("  Classifier Label:", results_dic[key][1])

