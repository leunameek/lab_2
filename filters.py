import cv2
import numpy as np


def filtro_media(imagen, tamano=3):
    """Aplica un filtro de media a la imagen."""
    kernel = np.ones((tamano, tamano), np.float32) / (tamano * tamano)
    return cv2.filter2D(imagen, -1, kernel)


def filtro_gaussiano(imagen, tamano=3, sigma=1):
    """Aplica un filtro gaussiano a la imagen."""
    return cv2.GaussianBlur(imagen, (tamano, tamano), sigma)


def filtro_mediana(imagen, tamano=3):
    """Aplica un filtro de mediana a la imagen."""
    return cv2.medianBlur(imagen, tamano)


def filtro_maximo(imagen, tamano=3):
    """Aplica un filtro de máximo a la imagen."""
    kernel = np.ones((tamano, tamano), np.uint8)
    return cv2.dilate(imagen, kernel)


def filtro_minimo(imagen, tamano=3):
    """Aplica un filtro de mínimo a la imagen."""
    kernel = np.ones((tamano, tamano), np.uint8)
    return cv2.erode(imagen, kernel)
