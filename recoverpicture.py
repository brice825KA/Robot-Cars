#! /usr/bin/env python3

import cv2
import numpy as np


def recover_color(pathpicture):
    imp = cv2.imread(pathpicture, -1)
    if imp is None:
        print("Erreur : impossible de charger l'image.")
        return
    image_hsv = cv2.cvtColor(imp, cv2.COLOR_BGR2HSV)
    cv2.imshow("HSV", image_hsv)
    lower = np.array([172, 78, 78])
    upper = np.array([172, 255, 255])
    mask = cv2.inRange(image_hsv, lower, upper)
    cv2.imshow("MASK", mask)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def recoverpicture():
    webcam = cv2.VideoCapture(0)
    if not webcam.isOpened():
        print("Erreur : impossible d'ouvrir la camera.")
        return
    valid = input("Voulez-vous charger une photo ? (o/n) ")
    if valid.lower() == "o":
        path = input("Chemin de la photo : ")
        recover_color(path)
        return
    while True:
        ret, frame = webcam.read()
        cv2.imshow("frame", frame)
        key = cv2.waitKey(1)
        if key == ord("q"):
            break
        elif key == ord(" "):
            name = input("Nom de la photo : ")
            cv2.imwrite(f"./{name}.jpg", frame)
            print("Snapshot saved.")
            recover_color(f"./{name}.jpg")
    webcam.release()
    cv2.destroyAllWindows()
