# file_copy_modify.py

def process_file():
    input_file = input("📂 Enter the filename to read: ").strip()

    try:
        # Read the content of the input file
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read()

        print("\n✅ Original File Content:")
        print(content)

        # Modify content (uppercase as an example)
        modified_content = content.upper()

        # Choose the output file
        output_file = input("\n💾 Enter the filename to save modified content: ").strip()

        # Write modified content into the new file
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(modified_content)

        print(f"\n🎉 Success! Modified content written to '{output_file}'")

    except FileNotFoundError:
        print(f"\n❌ Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"\n⚠️ Unexpected error: {e}")


if __name__ == "__main__":
    process_file()
