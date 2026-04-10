#example code
import math
class my_square:
    def __init__(
        self
        , new_row
        , new_column
        , new_descriptor
        ):
        self.row=new_row
        self.column=new_column
        self.descriptor=new_descriptor
        self.rainfall=None
        self.capacity=None
        self.drainrate=None
        self.transfer_rate=None
        self.water_currently_present=0.0
        match self.descriptor:
            case 'lowland':
                self.rainfall=0.0
                self.capacity=100.0
                self.drainrate=5.0
                self.transfer_rate=1.0
            case 'mountain':
                self.rainfall=15.0
                self.capacity=20.0
                self.drainrate=10.0
                self.transfer_rate=2.0
            case 'ocean':
                self.rainfall=0.0
                self.capacity=math.inf
                self.drainrate=0.0
                self.transfer_rate=0.0
            case _:
                print('Invalid')

all_squares = [
    [my_square(1, 1, 'Lowland'), my_square(1, 2, 'Lowland'), my_square(1, 3, 'Lowland')],
    [my_square(2, 1, 'Lowland'), my_square(2, 2, 'Mountain'), my_square(1, 1, 'Lowland')],
    [my_square(3, 1, 'Lowland'), my_square(3, 1, 'Lowland'), my_square(1, 1, 'Ocean')]
]

# print(all_squares)
#print(all_squares[1][1].rainfall)
#print(all_squares[1][1].capacity)
#print(all_squares[1][1].drain_rate)
for row in all_squares:
    for column in row:
        print(str(column.water_currently_present)+',',end='')
    print()
display_water()
#update resolution - 1 min
def display_water():
    print()
    for row in all_squares:
        for square in row:
            print(str(square.water_currently_present) + ' , ', end=' ')
        print()

display_water()


# Update resolution: 1 minute (1/60 hours)
def update():

    # Calculate water in from rainfall.
    for row in all_squares:
        for square in row:
            square.water_currently_present += square.rainfall / 60.0

    # Calculate water out from drainage.
    for row in all_squares:
        for square in row:
            square.water_currently_present -= min(square.drain_rate / 60.0,
                                                   square.water_currently_present)

    # Calculate water transfer.
    for row in all_squares:
        for square in row:
            if square.water_currently_present > square.capacity:

                # Water out.
                water_being_transferred = min(square.transfer_rate,
                                              square.water_currently_present)
                square.water_currently_present -= water_being_transferred

                # Water in.
                for row_adj in all_squares:
                    for square_adj in row_adj:
                        if (square_adj.row == square.row and
                            (square_adj.column == square.column + 1) or
                             square_adj.column == square.column - 1) or 
                           (square_adj.column == square.column and
                            (square_adj.row == square.row + 1 or
                             square_adj.row == square.row - 1)):
                            square_adj.water_currently_present += water_being_transferred / 4.0

    pass


update()
display_water()
