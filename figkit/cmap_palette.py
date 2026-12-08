from .colors import vig_list, mist_list, mdo_list


sequential = {
    "ember": ["#2B0B0B", "#8C1C13", "#D86018", "#FFCB05", "#FFF7D1"],
    "ocean": ["#0B1D3A", "#1F5F8B", "#5FA8B5", "#CFEBE3"],
    "bluepurple": ["#f5f9fd", "#e1ebf7", "#c2d5ee", "#9db8e2", "#7e9ad2", "#6a7fc2", "#5a63ad", "#4a4a94", "#341f5e"],
    "monsoon": ["#eef3f2", "#cfe3e0", "#9fcbc4", "#5fa9a3", "#2f8a86", "#1f6674", "#1a4459", "#142c40"],
    "budapest": ["#2F0D3A", "#6B1F5E", "#A3142B", "#D4644A", "#E8977F", "#F4D3CC"],
}

diverging = {
    "fluid": ["#2F65A7", "#A9CCE8", "#F5F5F5", "#F2B49A", "#9A3324"],
    "rdwtbl":["#1900FF", "#6169FB", "#FFFFFF","#FB6161" ,"#FF0000"],
    "madmax": ["#0E4C5A", "#3E8E95", "#A9D3CF", "#F4F1EA", "#F3C08A", "#D9692B", "#7A2A12"],

}

spectral = {
    "storm": ["#3C9A3C", "#F2D35A", "#E08A2E", "#8E2A12", "#1E2A4A", "#4A5C84", "#E6FFF4", "#8FD3C6", "#5A6E78"],
    "terrain": ["#A8D0EC", "#6FA2D4", "#3F6FB0", "#2B3E8C", "#1B2A5E", "#153B5C", "#2B6E7A", "#4A9C96", "#7CC2B4", "#D8F5E3", "#B7E5A0", "#7DC563", "#3E8A3A", "#2F5F2F", "#2A4A22", "#4E6A1E", "#708A24", "#9AA23A", "#C7D07A", "#EDF2C2", "#E8C9A0", "#D4A46E", "#B9834D", "#9A5E38", "#6E3C2A", "#3D2A24"],
    "radar": ["#CFEFFF", "#3CA0FF", "#0A3CE8", "#00C84B", "#007A2E", "#FFE600", "#FF8C00", "#E01010", "#A000B4", "#FFFFFF"],
    "watervapor": ["#7A3B00", "#D68A1F", "#F2E94E", "#9BD15C", "#2E9E5B", "#16B6C9", "#1F4FA8", "#0A1A4A", "#FFFFFF"],
}

# Colours at the first and last stop should match
cyclic = {
    "gbhcyc": ["#F4D3CC", "#F4D0C7", "#F2C5BA", "#EFB5A4", "#EA9E88", "#E2866D", "#D76C52", "#CA5643", "#BC413A", "#AE2B31", "#9D1833", "#801C4D", "#671F5D", "#5C1D58", "#541C55", "#4F1B53", "#4D1B52", "#4F1B53", "#541C55", "#5C1D58", "#671F5D", "#801C4D", "#9D1833", "#AE2B31", "#BC413A", "#CA5643", "#D76C52", "#E2866D", "#EA9E88", "#EFB5A4", "#F2C5BA", "#F4D0C7", "#F4D3CC"], # from grand budapest hotel (2014)
    "br2049cyc": ["#F4DDB0", "#F4DAAA", "#F4D29A", "#F2C480", "#EEB25C", "#E59A38", "#D4792B", "#C1561E", "#9E502E", "#7B4A3A", "#675A53", "#49676C", "#335C67", "#274C5B", "#1E4151", "#183A4C", "#16384A", "#183A4C", "#1E4151", "#274C5B", "#335C67", "#49676C", "#675A53", "#7B4A3A", "#9E502E", "#C1561E", "#D4792B", "#E59A38", "#EEB25C", "#F2C480", "#F4D29A", "#F4DAAA", "#F4DDB0"], # from blade runner 2049
    "tron": ["#E4FBFF", "#E0FAFF", "#D3F8FE", "#BEF4FD", "#9EEFFB", "#77E6F7", "#55D5E9", "#1FC2DA", "#15A0B6", "#0C8094", "#0C6679", "#0B5062", "#0B4354", "#0B3B4C", "#0B3645", "#0B3241", "#0B3140", "#0B3241", "#0B3645", "#0B3B4C", "#0B4354", "#0B5062", "#0C6679", "#0C8094", "#15A0B6", "#1FC2DA", "#55D5E9", "#77E6F7", "#9EEFFB", "#BEF4FD", "#D3F8FE", "#E0FAFF", "#E4FBFF"], # from TRON legacy
    "annihilation": ["#F2F7D8", "#EEF6D6", "#E2F1CF", "#D0EBC4", "#B6E1B5", "#97D5A7", "#77C5A4", "#4FB3A1", "#5A9AB5", "#5A80C8", "#7370C4", "#8660C1", "#744EA8", "#5B3E8E", "#49337A", "#3E2C6F", "#3A2A6B", "#3E2C6F", "#49337A", "#5B3E8E", "#744EA8", "#8660C1", "#7370C4", "#5A80C8", "#5A9AB5", "#4FB3A1", "#77C5A4", "#97D5A7", "#B6E1B5", "#D0EBC4", "#E2F1CF", "#EEF6D6", "#F2F7D8"],
    "solaris": ["#F1EAD2", "#EFE8CE", "#EAE3C4", "#E0DAB3", "#D4CF9D", "#C2C085", "#A9AD70", "#8E995A", "#6F824F", "#506C45", "#3F5540", "#2F423B", "#263836", "#213231", "#1D2E2D", "#1B2B2B", "#1A2A2A", "#1B2B2B", "#1D2E2D", "#213231", "#263836", "#2F423B", "#3F5540", "#506C45", "#6F824F", "#8E995A", "#A9AD70", "#C2C085", "#D4CF9D", "#E0DAB3", "#EAE3C4", "#EFE8CE", "#F1EAD2"],
    "underskin": ["#F5E6EE", "#F4E2EB", "#F3D5E3", "#EFC0D6", "#E9A4C4", "#DE83AF", "#CC6497", "#B7407F", "#933574", "#6F2A6A", "#4F2455", "#321D42", "#2F1E44", "#34214B", "#372451", "#392555", "#3A2656", "#392555", "#372451", "#34214B", "#2F1E44", "#321D42", "#4F2455", "#6F2A6A", "#933574", "#B7407F", "#CC6497", "#DE83AF", "#E9A4C4", "#EFC0D6", "#F3D5E3", "#F4E2EB", "#F5E6EE"],
    "exmachina": ["#F4F8FB", "#F2F7FA", "#ECF3F8", "#E2ECF4", "#D5E3EF", "#C3D7E8", "#AAC5DC", "#8EB1CE", "#6F93B1", "#507695", "#3E617D", "#2E4F68", "#244158", "#1D364B", "#182E42", "#152A3C", "#14283A", "#152A3C", "#182E42", "#1D364B", "#244158", "#2E4F68", "#3E617D", "#507695", "#6F93B1", "#8EB1CE", "#AAC5DC", "#C3D7E8", "#D5E3EF", "#E2ECF4", "#ECF3F8", "#F2F7FA", "#F4F8FB"],
}

qualitative = {
    "vig": vig_list,
    "mist": mist_list,
    "mdo": mdo_list,
    "rbgy": ["#D7261E", "#2E9E3E","#1F4FD1", "#F2B705"],
    "gbhql": ["#6B1F5E", "#A3142B", "#D4644A", "#8E5A6B"],
}
