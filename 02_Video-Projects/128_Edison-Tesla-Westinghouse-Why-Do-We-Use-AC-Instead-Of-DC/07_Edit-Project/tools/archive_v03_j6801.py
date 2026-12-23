"""J6801: the archive pictures HOS 128 v03 uses (0 cr, credited). One entry per picture, so reuse can be counted.
`file` is the exact Wikimedia Commons (or Library of Congress) file and `license` its rights statement as read from the
file page; None means not yet verified, and the plan stays NOT READY until every entry is verified (tools check)."""
P = lambda shows, query: {'shows': shows, 'search': query, 'file': None, 'url': None, 'license': None, 'date': None, 'verified_utc': None}
ARCHIVE = {
 'EDISON_1878': P('Thomas Edison portrait photograph, about 1878-1882 (age about 31-35)', 'Thomas Edison 1878 Brady'),
 'EDISON_1889': P('Thomas Edison portrait photograph taken in Paris, about 1889', 'Portrait of Thomas Edison taken in Paris'),
 'HOLBORN_VIADUCT': P("Engraving of London's Holborn Viaduct, about 1869-1882", 'Holborn Viaduct engraving'),
 'PEARL_STREET_EXTERIOR': P('1882 engraving of the Pearl Street central station building, Lower Manhattan', 'Pearl Street station 1882 engraving'),
 'WESTINGHOUSE_A': P('George Westinghouse portrait photograph, 1880s', 'George Westinghouse portrait'),
 'WESTINGHOUSE_B': P('A second, different George Westinghouse portrait (not WESTINGHOUSE_A)', 'George Westinghouse'),
 'STANLEY_A': P('William Stanley Jr. portrait photograph', 'William Stanley Jr'),
 'TESLA_A': P('Nikola Tesla portrait photograph by Napoleon Sarony, about 1890', 'Tesla Sarony 1890'),
 'TESLA_PATENT': P("Drawing sheet of Tesla's US patent 381,968 Electro-Magnetic Motor, granted 1 May 1888", 'US381968 Tesla motor patent'),
 'FERRARIS_A': P('Galileo Ferraris portrait photograph, about 1890', 'Galileo Ferraris'),
 'BLIZZARD_1888': P('Photograph of snapped and tangled wires in New York after the March 1888 blizzard', 'Blizzard of 1888 New York wires'),
 'NYC_WIRES_1880S': P('Photograph of dense overhead telegraph and electric wires on a New York street, 1880s', 'overhead wires New York 1880s'),
 'BROWN_A': P('Harold P. Brown portrait (photograph or published engraving)', 'Harold P. Brown'),
 'WEST_ORANGE_LAB': P("Photograph of Edison's West Orange laboratory buildings, about 1888-1890", 'Edison laboratory West Orange 1888'),
 'NY_CAPITOL': P('Photograph of the New York State Capitol, Albany, 1880s-1890s', 'New York State Capitol 1890'),
 'FAIR_CONSTRUCTION': P("Photograph of the World's Columbian Exposition halls under construction, 1891-1892", 'Columbian Exposition construction 1892'),
 'COURT_OF_HONOR': P("Photograph of the Court of Honor, World's Columbian Exposition, 1893", 'Court of Honor 1893'),
 'WHITE_CITY_NIGHT': P("Photograph of the World's Columbian Exposition illuminated at night, 1893", 'Columbian Exposition illuminated night'),
 'NIAGARA_1890S': P('Photograph of Niagara Falls in the 1890s', 'Niagara Falls 1890s photograph'),
 'ADAMS_PLANT': P('Photograph of the Adams Power Plant generator hall, Niagara Falls, about 1895-1896', 'Adams Power Plant Niagara'),
 'NIAGARA_LATER': P('Photograph of Buffalo or Niagara lit by electric light, about 1896-1901', 'Buffalo electric illumination 1901'),
}

VERIFIED = {  # read from the Commons API (imageinfo extmetadata) by J6801 on 2026-12-23; PD or 'No restrictions' only
 'EDISON_1878': {'file': 'File:Edison and phonograph edit1.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Edison_and_phonograph_edit1.jpg', 'license': 'Public domain', 'date': 'circa 1877', 'size_px': [2640, 3327], 'note': 'closest dated PD portrait: about 1877, age 30 (the line is about him at 34)', 'verified_utc': '2026-12-23T03:00Z'},
 'EDISON_1889': {'file': 'File:Portrait of Thomas Edison taken in Paris. (2e22ff675f494472862464315ff4a265).jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Portrait_of_Thomas_Edison_taken_in_Paris._(2e22ff675f494472862464315ff4a265).jpg', 'license': 'Public domain', 'date': 'circa 1889', 'size_px': [1268, 1924], 'note': '', 'verified_utc': '2026-12-23T03:00Z'},
 'HOLBORN_VIADUCT': {'file': 'File:LONDON ILLUSTR(1872) p1.033 THE NEW HOLBORN VIADUCT.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:LONDON_ILLUSTR(1872)_p1.033_THE_NEW_HOLBORN_VIADUCT.jpg', 'license': 'Public domain', 'date': '1872', 'size_px': [1779, 1382], 'note': '', 'verified_utc': '2026-12-23T03:00Z'},
 'PEARL_STREET_EXTERIOR': {'file': 'File:Edision PowerPlant, Pearl Street NYC.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Edision_PowerPlant,_Pearl_Street_NYC.jpg', 'license': 'Public domain', 'date': 'circa 1885', 'size_px': [2560, 1440], 'note': 'file description: "Edisons first central power plant for direct current (DC) in the Pearl Street, New York City", about 1885', 'verified_utc': '2026-12-23T03:00Z'},
 'WESTINGHOUSE_A': {'file': 'File:George Westinghouse 1884.png', 'url': 'https://commons.wikimedia.org/wiki/File:George_Westinghouse_1884.png', 'license': 'Public domain', 'date': 'Unknown date', 'size_px': [1000, 1313], 'note': '', 'verified_utc': '2026-12-23T03:00Z'},
 'WESTINGHOUSE_B': {'file': 'File:Geo. Westinghouse LCCN2014685004.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Geo._Westinghouse_LCCN2014685004.jpg', 'license': 'Public domain', 'date': '', 'size_px': [4216, 5835], 'note': 'LoC glass negative, undated; a different photograph from WESTINGHOUSE_A', 'verified_utc': '2026-12-23T03:00Z'},
 'TESLA_A': {'file': 'File:Tesla circa 1890.jpeg', 'url': 'https://commons.wikimedia.org/wiki/File:Tesla_circa_1890.jpeg', 'license': 'Public domain', 'date': 'circa 1890', 'size_px': [940, 1260], 'note': 'age 34, about 1890 (the line is 1884, age 27): closest dated PD portrait', 'verified_utc': '2026-12-23T03:00Z'},
 'FERRARIS_A': {'file': 'File:Galileo Ferraris.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Galileo_Ferraris.jpg', 'license': 'Public domain', 'date': 'circa 1890', 'size_px': [1134, 1707], 'note': '', 'verified_utc': '2026-12-23T03:00Z'},
 'BROWN_A': {'file': 'File:Harold P. Brown.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Harold_P._Brown.jpg', 'license': 'Public domain', 'date': '1895', 'size_px': [435, 616], 'note': 'only 435 x 616 px: frame small inside the picture, never full-frame', 'verified_utc': '2026-12-23T03:00Z'},
 'NY_CAPITOL': {'file': 'File:Albany - The State Capitol, 1900.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Albany_-_The_State_Capitol,_1900.jpg', 'license': 'No restrictions', 'date': '1900', 'size_px': [1728, 1248], 'note': '1900 photograph (the line is 1888-89)', 'verified_utc': '2026-12-23T03:00Z'},
 'FAIR_CONSTRUCTION': {'file': "File:Electrical building, World's Columbian Exposition, Chicago, 1892.jpg", 'url': 'https://commons.wikimedia.org/wiki/File:Electrical_building,_World%27s_Columbian_Exposition,_Chicago,_1892.jpg', 'license': 'Public domain', 'date': '1892-10-29', 'size_px': [8299, 5157], 'note': 'LoC photograph dated 29 Oct 1892, before the fair opened', 'verified_utc': '2026-12-23T03:00Z'},
 'COURT_OF_HONOR': {'file': 'File:Administration Building at Night, from Electricity Building, William Henry Jackson, 1893.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Administration_Building_at_Night,_from_Electricity_Building,_William_Henry_Jackson,_1893.jpg', 'license': 'Public domain', 'date': '1893', 'size_px': [4194, 5251], 'note': 'night view of the 1893 fair (W. H. Jackson)', 'verified_utc': '2026-12-23T03:00Z'},
 'WHITE_CITY_NIGHT': {'file': 'File:Agricultural Building At Night, From North West, William Henry Jackson, 1893.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Agricultural_Building_At_Night,_From_North_West,_William_Henry_Jackson,_1893.jpg', 'license': 'Public domain', 'date': '1893', 'size_px': [4200, 3254], 'note': '', 'verified_utc': '2026-12-23T03:00Z'},
}
for _k, _v in VERIFIED.items(): ARCHIVE[_k].update(_v)
VERIFIED2 = {  # J6801 second read, 2026-12-23
 'BLIZZARD_1888': {'file': 'File:Blizzard 1888 01.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Blizzard_1888_01.jpg', 'license': 'Public domain', 'date': 'Taken in\xa01888', 'size_px': [3208, 3911], 'note': 'New York City, 1888 (New-York Historical Society); in Commons Category:Great Blizzard of 1888', 'verified_utc': '2026-12-23T03:03Z'},
 'ADAMS_PLANT': {'file': 'File:Westinghouse Generators at Niagara Falls.jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Westinghouse_Generators_at_Niagara_Falls.jpg', 'license': 'Public domain', 'date': '1904', 'size_px': [804, 538], 'note': '1904 photo of the ten 5,000 HP Westinghouse generators at the Adams plant; only 804 px wide: frame inside the picture, never full-frame', 'verified_utc': '2026-12-23T03:03Z'},
 'NYC_WIRES_1880S': {'file': 'File:Amerikanischer Photograph um 1890 - Rose und Duane Street (Zeno Fotografie).jpg', 'url': 'https://commons.wikimedia.org/wiki/File:Amerikanischer_Photograph_um_1890_-_Rose_und_Duane_Street_(Zeno_Fotografie).jpg', 'license': 'Public domain', 'date': 'circa 1890', 'size_px': [2024, 2577], 'note': 'Rose and Duane Street, New York, about 1890; in Commons Category:Utility poles in New York City. Re-check shows the overhead wires before use', 'verified_utc': '2026-12-23T03:03Z'},
}
for _k, _v in VERIFIED2.items(): ARCHIVE[_k].update(_v)
