import numpy as np
import random


def ruido_gaussiano(imagen, media=0, desviacion=25):
    """Aplica ruido gaussiano a la imagen."""
    img = np.array(imagen / 255, dtype=float)
    var = (desviacion / 255.0) ** 2
    ruido = np.random.normal(media, var ** 0.5, img.shape)
    out = img + ruido
    if out.min() < 0:
        low_clip = -1.0
    else:
        low_clip = 0.0
    out = np.clip(out, low_clip, 1.0)
    out = np.uint8(out * 255)
    return out


def ruido_sal_pimienta(imagen, prob=0.05):
    """Aplica ruido de sal y pimienta a la imagen."""
    salida = np.zeros(imagen.shape, np.uint8)
    thres = 1 - prob
    for i in range(imagen.shape[0]):
        for j in range(imagen.shape[1]):
            rdn = random.random()
            if rdn < prob:
                salida[i][j] = 0
            elif rdn > thres:
                salida[i][j] = 255
            else:
                salida[i][j] = imagen[i][j]
    return salida


def ruido_multiplicativo(imagen, media=0, desviacion=0.3):
    """Aplica ruido multiplicativo a la imagen."""
    gauss = np.random.normal(media, desviacion, imagen.shape).astype('float32')
    ruidosa = imagen.astype('float32') * (1 + gauss)
    ruidosa = np.clip(ruidosa, 0, 255)
    return ruidosa.astype('uint8')
