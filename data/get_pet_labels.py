#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_pet_labels.py
#
# PROGRAMMER: Karthick S
# DATE CREATED: 28/08/2026
# REVISED DATE:
# PURPOSE: Create the function get_pet_labels that creates the pet labels from
#          the image's filename.
#
##

# Imports python modules
from os import listdir


# TODO 2: Define get_pet_labels function
def get_pet_labels(image_dir):
    """
    Creates a dictionary of pet labels (results_dic) based upon the filenames
    of the image files.

    Parameters:
     image_dir - The (full) path to the folder of images that are to be
                 classified by the classifier function (string)

    Returns:
      results_dic - Dictionary with 'key' as image filename and 'value' as a
      List. The list contains:
         index 0 = pet image label (string)
    """

    # Creates empty dictionary
    results_dic = {}

    # Creates list of filenames in the image directory
    filename_list = listdir(image_dir)

    # Process each filename
    for filename in filename_list:

        # Check if the file is an image
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):

            # Get the pet label from the filename
            # Example:
            # Boston_terrier_02259.jpg
            # becomes:
            # boston terrier
            pet_label = filename.lower()

            # Remove the file extension
            pet_label = pet_label.rsplit('.', 1)[0]

            # Replace underscores with spaces
            pet_label = pet_label.replace('_', ' ')

            # Remove the image number from the end
            pet_label = pet_label.rsplit(' ', 1)[0]

            # Remove leading/trailing whitespace
            pet_label = pet_label.strip()

            # Add filename and pet label to dictionary
            results_dic[filename] = [pet_label]

    # Return the results dictionary
    return results_dic
