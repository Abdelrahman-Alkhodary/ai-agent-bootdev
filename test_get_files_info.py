from functions.get_files_info import get_files_info

calc_dir_result = get_files_info("calculator", ".")
calc_dir_result = "Result for current directory:\n" + calc_dir_result
print(calc_dir_result)

calc_pkg_dir_result = get_files_info("calculator", "pkg")
calc_pkg_dir_result = "Result for 'pkg' directory:\n" + calc_pkg_dir_result
print(calc_pkg_dir_result)

calc_bin_dir_result = get_files_info("calculator", "/bin")
calc_bin_dir_result = 'Result for "/bin" directory:\n' + calc_bin_dir_result
print(calc_bin_dir_result)

calc_dot_dir_result = get_files_info("calculator", "../")
calc_dot_dir_result = 'Result for "../" directory:\n' + calc_dot_dir_result
print(calc_dot_dir_result)