#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/adjust_results4_isadog.py
#
# PROGRAMMER: Karthick S
# DATE CREATED: 28/08/2026
# REVISED DATE:
#
# PURPOSE: Create a function adjust_results4_isadog that adjusts the results
#          dictionary to indicate whether or not the pet image label is of-a-dog,
#          and whether or not the classifier image label is of-a-dog.
#
##

# TODO 4: Define adjust_results4_isadog function
def adjust_results4_isadog(results_dic, dogfile):
    """
    Adjusts the results dictionary to determine if the pet image and classifier
    labels are dogs.

    Parameters:
      results_dic - Dictionary containing pet image and classifier results.
      dogfile - Text file containing names of all dogs.

    Returns:
      None
    """

    # Create a set to store all dog names
    dog_names = set()

    # Open the dog names file
    with open(dogfile, "r") as infile:

        # Read each line from the file
        for line in infile:

            # Remove whitespace and convert to lowercase
            dog_names.add(line.strip().lower())

    # Loop through every image in results_dic
    for key in results_dic:

        # Get the actual pet label
        pet_label = results_dic[key][0].lower().strip()

        # Get the classifier label
        classifier_label = results_dic[key][1].lower().strip()

        # Determine if the actual pet is a dog
        if pet_label in dog_names:
            is_pet_dog = 1
        else:
            is_pet_dog = 0

        # Determine if the classifier classified the image as a dog
        # Classifier labels can contain multiple names separated by commas.
        is_classifier_dog = 0

        for label in classifier_label.split(","):
            if label.strip() in dog_names:
                is_classifier_dog = 1
                break

        # Add the two values to the results dictionary
        results_dic[key].extend([is_pet_dog, is_classifier_dog])
