#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/calculates_results_stats.py
#
# PROGRAMMER: Karthick S
# DATE CREATED: 28/08/2026
# REVISED DATE:
#
# PURPOSE: Create a function calculates_results_stats that calculates the
#          statistics of the results of the program run using the classifier's
#          model architecture to classify the images.
#
##

# TODO 5: Define calculates_results_stats function
def calculates_results_stats(results_dic):
    """
    Calculates statistics of the results of the program run using classifier's
    model architecture to classify pet images.

    Parameters:
      results_dic - Dictionary with key as image filename and value as a List
                    index 0 = pet image label
                    index 1 = classifier label
                    index 2 = 1/0 where 1 = match and 0 = no match
                    index 3 = 1/0 where 1 = pet image is a dog
                    index 4 = 1/0 where 1 = classifier says image is a dog

    Returns:
      results_stats_dic - Dictionary containing the results statistics.
    """

    # Creates empty dictionary for statistics
    results_stats_dic = {}

    # Number of images
    n_images = len(results_dic)

    # Initialize counters
    n_dogs_img = 0
    n_notdogs_img = 0
    n_match = 0
    n_correct_dogs = 0
    n_correct_notdogs = 0
    n_correct_breed = 0

    # Loop through each image
    for key in results_dic:

        # Get the result list for this image
        results = results_dic[key]

        # Count dog and non-dog images
        if results[3] == 1:
            n_dogs_img += 1
        else:
            n_notdogs_img += 1

        # Count correct label matches
        if results[2] == 1:
            n_match += 1

        # Count correctly classified dogs
        if results[3] == 1 and results[4] == 1:
            n_correct_dogs += 1

        # Count correctly classified non-dogs
        if results[3] == 0 and results[4] == 0:
            n_correct_notdogs += 1

        # Count correctly classified dog breeds
        if results[3] == 1 and results[2] == 1:
            n_correct_breed += 1

    # Store counts in results_stats_dic
    results_stats_dic['n_images'] = n_images
    results_stats_dic['n_dogs_img'] = n_dogs_img
    results_stats_dic['n_notdogs_img'] = n_notdogs_img
    results_stats_dic['n_match'] = n_match
    results_stats_dic['n_correct_dogs'] = n_correct_dogs
    results_stats_dic['n_correct_notdogs'] = n_correct_notdogs
    results_stats_dic['n_correct_breed'] = n_correct_breed

    # Calculate percentages
    if n_images > 0:
        results_stats_dic['pct_match'] = (
            n_match / n_images
        ) * 100
    else:
        results_stats_dic['pct_match'] = 0.0

    if n_dogs_img > 0:
        results_stats_dic['pct_correct_dogs'] = (
            n_correct_dogs / n_dogs_img
        ) * 100

        results_stats_dic['pct_correct_breed'] = (
            n_correct_breed / n_dogs_img
        ) * 100
    else:
        results_stats_dic['pct_correct_dogs'] = 0.0
        results_stats_dic['pct_correct_breed'] = 0.0

    if n_notdogs_img > 0:
        results_stats_dic['pct_correct_notdogs'] = (
            n_correct_notdogs / n_notdogs_img
        ) * 100
    else:
        results_stats_dic['pct_correct_notdogs'] = 0.0

    # Return the statistics dictionary
    return results_stats_dic
