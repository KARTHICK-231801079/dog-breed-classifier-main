#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#
# PROGRAMMER: Karthick S
# DATE CREATED: 29/08/2026
# REVISED DATE:
# PURPOSE: Create a function classify_images that uses the classifier function
#          to create the classifier labels and then compares the classifier
#          labels to the pet image labels.
#
##

# Imports classifier function for using CNN to classify images
from classifier import classifier


# TODO 3: Define classify_images function
def classify_images(images_dir, results_dic, model):
    """
    Creates classifier labels with classifier function, compares pet labels to
    the classifier labels, and adds the classifier label and the comparison
    of the labels to the results dictionary using the extend function.

    Parameters:
      images_dir - The path to the folder containing pet images (string)
      results_dic - Dictionary containing image filenames and pet labels
      model - CNN architecture: resnet, alexnet, or vgg

    Returns:
      None
    """

    # Loop through each image filename in results_dic
    for key in results_dic:

        # Create the full path to the image
        image_path = images_dir + key

        # Classify the image using the CNN classifier
        classifier_label = classifier(image_path, model)

        # Convert classifier label to lowercase and remove
        # leading/trailing whitespace
        classifier_label = classifier_label.lower().strip()

        # Get the actual pet label from results_dic
        pet_label = results_dic[key][0]

        # Check if the pet label is in the classifier label
        if pet_label in classifier_label:
            results_dic[key].extend([classifier_label, 1])
        else:
            results_dic[key].extend([classifier_label, 0])
