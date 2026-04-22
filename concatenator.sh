for file in *; do
	if [ -f "$file" ]; then
		echo "#code_file_name: $file" >> allcodes.txt
		cat "$file" >> allcodes.txt
		echo "" >> allcodes.txt
	fi
done
