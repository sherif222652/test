import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0
        self.__delivery_fee = 0
        self.__destination = destination

        self.Description = description
        self.Weight = weight
        self.__delivery_fee = delivery_fee

    @property
    def TrackingCode(self):
        return self.__tracking_code

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = str(value).strip()

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, value):
        self.__delivery_fee = value

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        self.__destination = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def PrintShipment(self):
        print(f"Tracking Code: {self.TrackingCode}")
        print(f"Description: {self.Description}")
        print(f"Weight: {self.Weight} KG")
        print(f"Delivery Fee: {self.DeliveryFee} EGP")
        print(f"Destination: {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost: {self.EstimatedCost} EGP")
        print()


class DeliveryCenter:
    MAX_SHIPMENTS = 10

    def __init__(self):
        self.__shipments = [None] * DeliveryCenter.MAX_SHIPMENTS

    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.MAX_SHIPMENTS:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.MAX_SHIPMENTS:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(DeliveryCenter.MAX_SHIPMENTS):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


def read_number(prompt, number_type, must_be_positive=True):
    while True:
        try:
            value = number_type(input(prompt))
            if must_be_positive and value <= 0:
                print("Value must be greater than 0. Try again.")
                continue
            return value
        except ValueError:
            print("Invalid number. Try again.")


def read_shipment(number):
    print(f"Enter Shipment {number} Data")
    tracking_code = input("Tracking Code: ").strip()

    while True:
        description = input("Description: ")
        if description.strip() != "":
            break
        print("Description cannot be empty. Try again.")

    weight = read_number("Weight: ", float)
    weight = int(weight) if weight == int(weight) else weight
    fee = read_number("Delivery Fee: ", float)
    fee = int(fee) if fee == int(fee) else fee

    city = input("City: ").strip()
    street = input("Street: ").strip()
    building = read_number("Building Number: ", int)

    address = DeliveryAddress(city, street, building)
    return Shipment(tracking_code, description, weight, fee, address)


def main():
    center = DeliveryCenter()

    for i in range(1, 4):
        shipment = read_shipment(i)
        if center.AddShipment(shipment):
            print("\nShipment added successfully.\n")
        else:
            print("\nDelivery center is full.\n")

    print("--- All Shipments ---")
    for i in range(3):
        s = center[i]
        if s is not None:
            s.PrintShipment()

    code = input("Enter a tracking code to search: ").strip()

    found = None
    for i in range(DeliveryCenter.MAX_SHIPMENTS):
        s = center[i]
        if s is not None and s.TrackingCode.lower() == code.lower():
            found = s
            break

    if found is not None:
        print(f"Shipment found: {found.TrackingCode} - {found.Description}")
    else:
        print("Shipment not found.")

    print("\n--- DeliveryAddress Copy Behavior ---")
    original = DeliveryAddress("Cairo", "Tahrir Street", 15)
    duplicate = copy.copy(original)   
    duplicate.City = "Alexandria"
    duplicate.Street = "Corniche Street"
    duplicate.BuildingNumber = 99
    print("Original:", original.GetFullAddress())
    print("Copy    :", duplicate.GetFullAddress())


main()
