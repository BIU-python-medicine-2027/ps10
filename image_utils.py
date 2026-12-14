from PIL import Image
import numpy as np
from scipy.signal import convolve2d


def load_image(file_path):
    image = Image.open(file_path)
    image_array = np.array(image)
    return image_array


def edge_detection(img):
  img_gray = img.mean(axis=2)
  kernelY = np.array([[1, 2, 1], [0, 0, 0], [-1, -2, -1]])
  kernelX = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
  edgeX = convolve2d(img_gray, kernelX, mode='same')
  edgeY = convolve2d(img_gray, kernelY, mode='same')
  edgeMAG = np.sqrt(edgeX**2 + edgeY**2)
  return edgeMAG
