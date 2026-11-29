from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg


def main() -> None:
    print("Program starting.")
    Dwg = Drawing()
    while True:
        print("Options:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")
        choice = int(input("Your choice: "))
        if choice == 0:
            print("Exiting program.")
            break
        elif choice == 1:
            print("Insert square")
            left = float(input("- Left edge position: "))
            top = float(input("- Top edge position: "))
            side = float(input("- Side length: "))
            fill_color = input("- Fill color: ")
            stroke_color = input("- Stroke color: ")
            drawSquare(
                Dwg,
                left=left,
                top=top,
                sideLength=side,
                color=fill_color,
                strokeColor=stroke_color,
            )
        elif choice == 2:
            print("Insert circle")
            cx = float(input("- Center X coord: "))
            cy = float(input("- Center Y coord: "))
            radius = float(input("- Radius: "))
            fill_color = input("- Fill color: ")
            stroke_color = input("- Stroke color: ")
            drawCircle(
                Dwg,
                centerX=cx,
                centerY=cy,
                radius=radius,
                color=fill_color,
                stroke=stroke_color,
            )
        elif choice == 3:
            filename = input("Insert filename: ")
            print(f'Saving file to "{filename}"')
            proceed = input("Proceed (y/n)?: ")
            if proceed.lower() == "y":
                saveSvg(Dwg, filename)
                print("Vector saved successfully!")
    print("\nProgram ending.")
    return None


if __name__ == "__main__":
    main()