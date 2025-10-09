from scripts.filter import filter_mdpaths
from scripts.finder import find_target_dir
from scripts.loader import generate_text_from_mdpaths
from scripts.renamer import rename_files_prefix
from scripts.searcher import search_mdfiles_in_target
from scripts.writer import output_of_text_to_path

from config.settings import DEV_OUTPUT_FILE

target_dir = find_target_dir(["Development", "Docker"])
mdfiles = search_mdfiles_in_target(target_dir)
filtered_mdfiles = filter_mdpaths(mdfiles, "Index", include=False)
renamed_mdfiles = rename_files_prefix(
    filtered_mdfiles, r"Part(\d+)", r"第\1部", use_regex=True
)
g = generate_text_from_mdpaths(renamed_mdfiles)
text = next(g)
output_of_text_to_path(text, DEV_OUTPUT_FILE)
