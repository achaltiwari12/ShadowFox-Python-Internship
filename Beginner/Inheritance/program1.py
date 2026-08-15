class MobilePhone:

    def __init__(self, screen_type, network_type, dual_sim,
                 front_camera, rear_camera, ram, storage):

        self.screen_type = screen_type
        self.network_type = network_type
        self.dual_sim = dual_sim
        self.front_camera = front_camera
        self.rear_camera = rear_camera
        self.ram = ram
        self.storage = storage

    def make_call(self):
        print("Calling...")

    def receive_call(self):
        print("Receiving Call...")

    def take_a_picture(self):
        print("Picture Captured.")

    def display_details(self):
        print("Screen Type :", self.screen_type)
        print("Network Type:", self.network_type)
        print("Dual SIM    :", self.dual_sim)
        print("Front Camera:", self.front_camera)
        print("Rear Camera :", self.rear_camera)
        print("RAM         :", self.ram)
        print("Storage     :", self.storage)


class Apple(MobilePhone):

    def __init__(self, model, screen_type, network_type, dual_sim,
                 front_camera, rear_camera, ram, storage):

        super().__init__(screen_type, network_type, dual_sim,
                         front_camera, rear_camera, ram, storage)

        self.model = model

    def show(self):
        print("=" * 40)
        print("Apple Model :", self.model)
        self.display_details()
        self.make_call()
        self.receive_call()
        self.take_a_picture()


class Samsung(MobilePhone):

    def __init__(self, model, screen_type, network_type, dual_sim,
                 front_camera, rear_camera, ram, storage):

        super().__init__(screen_type, network_type, dual_sim,
                         front_camera, rear_camera, ram, storage)

        self.model = model

    def show(self):
        print("=" * 40)
        print("Samsung Model :", self.model)
        self.display_details()
        self.make_call()
        self.receive_call()
        self.take_a_picture()


# Apple Objects

iphone1 = Apple(
    "iPhone 13",
    "Touch Screen",
    "5G",
    True,
    "12MP",
    "48MP",
    "4GB",
    "64GB"
)

iphone2 = Apple(
    "iPhone SE",
    "Touch Screen",
    "4G",
    False,
    "8MP",
    "16MP",
    "3GB",
    "32GB"
)


# Samsung Objects

samsung1 = Samsung(
    "Galaxy S23",
    "Touch Screen",
    "5G",
    True,
    "16MP",
    "48MP",
    "4GB",
    "64GB"
)

samsung2 = Samsung(
    "Galaxy M14",
    "Touch Screen",
    "4G",
    True,
    "8MP",
    "32MP",
    "3GB",
    "32GB"
)


# Display All Objects

iphone1.show()
print()

iphone2.show()
print()

samsung1.show()
print()

samsung2.show()