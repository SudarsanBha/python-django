#importing whole module
import converter

print(converter.lbs_to_kg(100))

# only importing specifin function from converter module. works the same.
from converter import kg_to_lbs

print(kg_to_lbs(100))
