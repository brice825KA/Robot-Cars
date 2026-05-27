#! /usr/bin/env python3

import cv2

def recoverpicture():
	webcam = cv2.VideoCapture(2)
	if not webcam.isOpened():
		print("Erreur : impossible d'ouvrir la camera.")
		return
	while True:
		ret, frame = webcam.read()
		cv2.imshow('frame', frame)
		if cv2.waitKey(1) & 0xFF == ord('q'):
			break
	webcam.release()
	cv2.destroyAllWindows()