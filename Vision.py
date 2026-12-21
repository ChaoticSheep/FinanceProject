import skimage as ski

camera = ski.data.camera()
print(type(camera))
print(camera.shape)

coins = ski.data.coins()
threshold_value = ski.filters.threshold_otsu(coins)
print(threshold_value)