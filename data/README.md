# Data dictionary
Each hotel row is [ID, city, nightly price in JPY, latitude, longitude, amenities, English description, check-in]. Prices assume identical dates, occupancy and taxes. Null means unreported. Translation rows are [source, candidate, human reference]. References are illustrative. Judgments use 0 irrelevant, 1 weak, 2 good, 3 excellent. All same-city alternatives for A and D are judged. Other queries have no evaluation labels.

B matches A's facilities. C is closer but is a hostel. D is a luxury alternative. E is a cross-city negative. F has limited facilities. Test whether your model confuses proximity with substitutability.
