def explore_doghouse(areas, energy):
    interesting_items = 0
    for area in range(1, areas + 1):
        if energy <= 0:
            break
        
        if area % 3 == 0 and area % 5 == 0:
            interesting_items += 1
            break
        
        if area % 3 == 0:
            interesting_items += 1
            energy += 2
            continue
        
        if area % 5 == 0:
            interesting_items += 1
            energy -= 1
            continue
    
    return interesting_items