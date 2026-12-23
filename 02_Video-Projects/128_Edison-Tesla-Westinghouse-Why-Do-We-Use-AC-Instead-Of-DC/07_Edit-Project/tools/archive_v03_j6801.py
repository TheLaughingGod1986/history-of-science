"""J6801: the archive pictures HOS 128 v03 uses (0 cr, credited). One entry per picture, so reuse can be counted.
`file` is the exact Wikimedia Commons (or Library of Congress) file and `license` its rights statement as read from the
file page; None means not yet verified, and the plan stays NOT READY until every entry is verified (tools check)."""
P = lambda shows, query: {'shows': shows, 'search': query, 'file': None, 'url': None, 'license': None, 'date': None, 'verified_utc': None}
ARCHIVE = {
 'EDISON_1878': P('Thomas Edison portrait photograph, about 1878-1882 (age about 31-35)', 'Thomas Edison 1878 Brady'),
 'EDISON_1889': P('Thomas Edison portrait photograph taken in Paris, about 1889', 'Portrait of Thomas Edison taken in Paris'),
 'HOLBORN_VIADUCT': P("Engraving of London's Holborn Viaduct, about 1869-1882", 'Holborn Viaduct engraving'),
 'PEARL_STREET_EXTERIOR': P('1882 engraving of the Pearl Street central station building, Lower Manhattan', 'Pearl Street station 1882 engraving'),
 'PEARL_DYNAMO_ROOM': P('1882 Scientific American engraving of the Pearl Street dynamo room', 'Pearl Street dynamo room Scientific American 1882'),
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
 'AUBURN_PRISON': P('Photograph or engraving of Auburn Prison exterior, 19th century', 'Auburn Prison 19th century'),
 'KEMMLER_PAPER': P('An August 1890 newspaper front page reporting the Kemmler execution (Chronicling America)', 'Kemmler execution 1890 newspaper'),
 'FAIR_CONSTRUCTION': P("Photograph of the World's Columbian Exposition halls under construction, 1891-1892", 'Columbian Exposition construction 1892'),
 'COURT_OF_HONOR': P("Photograph of the Court of Honor, World's Columbian Exposition, 1893", 'Court of Honor 1893'),
 'WHITE_CITY_NIGHT': P("Photograph of the World's Columbian Exposition illuminated at night, 1893", 'Columbian Exposition illuminated night'),
 'NIAGARA_1890S': P('Photograph of Niagara Falls in the 1890s', 'Niagara Falls 1890s photograph'),
 'ADAMS_PLANT': P('Photograph of the Adams Power Plant generator hall, Niagara Falls, about 1895-1896', 'Adams Power Plant Niagara'),
 'NIAGARA_LATER': P('Photograph of Buffalo or Niagara lit by electric light, about 1896-1901', 'Buffalo electric illumination 1901'),
}
