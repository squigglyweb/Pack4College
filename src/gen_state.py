import os, re, json, html
D = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r'<style>(.*?)</style>', open(D + '/jmu-packing-list.html').read(), re.S).group(1)
e = html.escape
A = 'https://claude.ai/artifact/'
HOME = A + 'CYXJ1dUWknL13t4LPhRnh8'
T = ['bed', 'micro', 'fridge', 'fryer', 'raise', 'walls']
S = [
 ('Appalachian State', 'Boone', 'QuJ7DiwDvadrcRGHJoYVhi', [
  ('l', 'Varies by room. Wait for your assignment before buying sheets.'), ('l', 'One per room, 1200 watts max. None extra in MicroFridge rooms.'),
  ('l', 'One small one per room. None extra in MicroFridge rooms.'), ('u', "Not on the school's lists. Appliances over 1200 watts and open-coil appliances are banned."),
  ('l', 'Bed risers in six halls only. Lofts only if the University provides them.'), ('l', "Poster putty or painter's tape. Command strips are banned.")]),
 ('Chowan University', 'Murfreesboro', 'ArYNZg1Lt8vZ37UPdok2cA', [
  ('y', 'Twin XL.'), ('l', '1 cubic foot or less.'), ('l', '4.0 cubic feet or less.'),
  ('u', "Not on the school's list. Deep fryers and appliances with glowing elements are not allowed."), ('u', 'Not stated.'), ('y', 'Mounting tape or sticky putty.')]),
 ('East Carolina', 'Greenville', '7441846wgS5rHWnoqFugKz', [
  ('y', '80 inch mattress, which is the Twin XL length.'), ('n', 'Do not bring one. A microwave is supplied in the room.'),
  ('n', 'Do not bring one. A refrigerator is supplied in the room.'), ('n', 'Prohibited.'),
  ('l', 'UL-listed bed lifts only. Other lofts are prohibited.'), ('l', 'Command strips on concrete or block walls. Poster tape or small tacks on drywall.')]),
 ('Elizabeth City State', 'Elizabeth City', '6anDL8xV97kWkzhigLRRGn', [
  ('u', "Not stated on the school's moving-in page."), ('l', '1000 watts or less.'), ('l', 'Up to 5 cubic feet.'),
  ('u', "Not on the school's list."), ('u', 'Not stated.'), ('l', 'Removable wall tape. No hammers or nails.')]),
 ('NC A&T', 'Greensboro', 'UaHtrFEk9TrnMB5B9ZPUfm', [
  ('y', 'Twin XL, 36 x 80 inches.'), ('n', 'Do not bring one. A MicroFridge is provided.'), ('n', 'Do not bring one. A MicroFridge is provided.'),
  ('n', 'Prohibited.'), ('n', 'Lofts are prohibited.'), ('u', 'Nails, thumbtacks and Command strips are all banned, and no approved method is named.')]),
 ('NC Central', 'Durham', 'UwghgjBA1jFq1RQA8cSrCg', [
  ('y', 'Extra-long twin.'), ('l', '800 watts or less.'), ('l', 'Under 3.5 cubic feet.'),
  ('l', 'Only in the Eagle Landing and Alston Avenue kitchens.'), ('u', 'Not stated.'), ('u', 'Not stated.')]),
 ('NC State', 'Raleigh', 'WDnsJz7a9XnkfdjGyg7bB2', [
  ('y', 'Twin XL. Full-size in Wolf Village and Wolf Ridge.'), ('l', 'Allowed if third-party certified.'), ('u', 'No clear size rule. Ask University Housing.'),
  ('u', "The school's own pages disagree. Ask University Housing."), ('u', 'Not stated.'), ('l', "Removable strips or painter's tape, on no more than 75 percent of a wall.")]),
 ('UNC Chapel Hill', 'Chapel Hill', 'BZMHeQEbatXodQnTakME5x', [
  ('y', 'Twin XL in every furnished hall and apartment.'), ('l', 'Allowed under 1000 watts, plugged straight into the wall.'), ('l', 'One per student, 4.5 cubic feet.'),
  ('y', 'Approved, under 1000 watts.'), ('y', 'Beds are loftable and come with a safety rail.'), ('u', 'Not stated.')]),
 ('UNC Charlotte', 'Charlotte', '2snAeVNFT6PUXniGnPByu7', [
  ('u', "Not stated on the school's packing list."), ('y', 'Allowed.'), ('l', 'Up to 4.5 cubic feet.'),
  ('l', 'Apartment kitchens only.'), ('l', 'Bed risers yes. Loft beds no.'), ('l', 'Small tacks or push pins. The school warns about Command strips.')]),
 ('UNC Greensboro', 'Greensboro', 'VZnkuKsejYsHvup1wkKfoN', [
  ('l', 'Twin XL or full XL, depending on the hall.'), ('l', 'Under 800 watts.'), ('l', '3.5 cubic feet or smaller.'),
  ('n', 'Prohibited.'), ('n', 'Lofts are prohibited.'), ('l', 'Command strips and blue tape in traditional halls. Thumb tacks in suites and apartments.')]),
 ('UNC Pembroke', 'Pembroke', 'QLMa5CTA21nw4MCjJJDnXW', [
  ('y', 'Twin XL, 80 x 36 inches.'), ('l', 'One per room, 1200 watts max.'), ('l', 'One per resident, 4.5 cubic feet.'),
  ('n', 'Prohibited.'), ('u', 'Not stated.'), ('y', 'Poster putty or Command strips.')]),
 ('UNC Wilmington', 'Wilmington', '1gj7fs9AJQEtxcc2ExMb3i', [
  ('l', 'Full or Twin XL, depending on the hall.'), ('u', 'Not stated.'), ('u', 'Not stated.'),
  ('u', "Not on the school's list."), ('n', 'Third-party loft beds are prohibited.'), ('l', 'Command strips or thumbtacks, depending on the hall.')]),
 ('Western Carolina', 'Cullowhee', 'Rr4bdL1fTgBARtWtkyrcT6', [
  ('y', 'Extra-long, all beds.'), ('l', '800 watts or less.'), ('l', 'About 4.5 cubic feet, 5 amps or less.'),
  ('n', 'Prohibited.'), ('y', 'Beds can be lofted or bunked.'), ('l', 'Poster mounting gum. No wall installations.')]),
 ('Winston-Salem State', 'Winston-Salem', 'E4zzoF5SvzEFMCkeX7QD5y', [
  ('y', 'Twin XL. Full-size in Rams Commons.'), ('l', '900 watts max. Not allowed in five halls.'), ('l', '4 cubic feet max. Not allowed in Covington.'),
  ('n', 'Prohibited.'), ('n', 'Bed risers are prohibited.'), ('l', 'Double-sided tape only.')]),
]
data = [{'n': n, 'c': c, 'u': A + u, 'a': {T[i]: list(v) for i, v in enumerate(vals)}} for n, c, u, vals in S]
links = ''.join('<li><a href="%s">%s</a><span class="where">%s</span></li>' % (A + u, e(n), e(c)) for n, c, u, _ in S)
EXTRA = '''
.crumb { font-size: 0.82rem; color: var(--band-muted); margin-top: 1.25rem; }
.topics { display: flex; flex-wrap: wrap; gap: 8px; }
.topics button { font: inherit; font-size: 0.9rem; font-weight: 600; padding: 8px 14px; border: 2px solid var(--ink); background: none; color: var(--ink); cursor: pointer; }
.topics button[aria-pressed="true"] { background: var(--ink); color: var(--bg); }
.tally { font-size: 0.9rem; color: var(--muted); }
.cmp { list-style: none; margin: 0; padding: 0; }
.cmp li { display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; padding: 12px 0; border-bottom: 1px solid var(--rule); align-items: baseline; }
.cmp a { font-weight: 600; }
.cmp .pill { font-size: 0.68rem; font-weight: 700; letter-spacing: 0.07em; text-transform: uppercase; white-space: nowrap; }
.cmp .y { color: var(--ok); } .cmp .n { color: var(--no); } .cmp .l { color: var(--warn); } .cmp .u { color: var(--muted); }
.cmp p { grid-column: 1 / -1; font-size: 0.93rem; color: var(--muted); }
.all { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 0 24px; }
.all li { border-bottom: 1px solid var(--rule); padding: 10px 0; display: flex; flex-direction: column; }
.all a { font-weight: 600; }
.all .where { font-size: 0.85rem; color: var(--muted); }
'''
page = '''<title>North Carolina Packing Lists</title>
<meta name="description" content="North Carolina college packing lists, compared. See which NC colleges allow microwaves, air fryers, mini-fridges and Command strips in the dorms, school by school.">
<meta property="og:title" content="North Carolina College Packing Lists: Dorm Rules Compared">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap">
<style>%(css)s%(extra)s</style>

<header class="hero">
  <div class="wrap">
    <div class="brand"><img class="logo" alt="Pack4College" width="688" height="256" src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAArAAAAEACAYAAABLZkVeAAAACXBIWXMAAAsSAAALEgHS3X78AAAZRUlEQVR4nO3dWXLjuLYFUPpFfXosnkyO05PxWPzv91GpukolG5BEcwCsFeG4t6rUgJ20dXgIvv38/CwAOXx/fpz+QHn/9fVWYiwAjOtNgAXuuhJcXwmyAKQSYIFbcoTXZ5GD7N6yRh43wGgEWOCy3OH1WZRAqC0CIB4BFrjkoBqZ8vzDx7QMgtoiAOISYIHTtsJdSnDdeL3N/1Y7BJaoKguyAHkJsMApawFvL7iuhdO1x2+F2Jrh7yi8vo47pYr89FwhFiATARY45TXknQmja56f3zLE5qgqHy23EAuQhwALJDsKr2eC69brbFRsiwa/s1XlhNfb/G9CLMB9/9d6AEAfjk6vXw2vr8/dqOgW+6V9pSXi8bflTvgF4JgKLJBkr/p6J7ymvmapymWuloiofb0AI1KBBQ7VCK8tpLREpC7f2mNVYgHKEGCBy3KH173Xy91GUKqfNyXElmyJAJiBAAucUquq2LJ6eTeY91yVBuiBAAvs2qoW9hzSarREHF2YBsB1AiyQbMQgNuIyAYxOgAWmstd/2nNPL8BMBFhg04jtA89GmU0BYDYCLDCNllVPrQoA+QiwQJLRApjqK0C/BFgAALoiwAKn9FqtHL2fF2Am/7QeAMxsLVS9//p6azGWVyNfJT9aOwTAbARYqCglFK5Mst880I4a+FRfAfokwEIFd6qZj+dGCLK9el7/o4ZxgJnogYXCcp2Kj3BKX8USgAgEWCgod+iMEGJ7E/XiLRV1gOu0EEAhe2Hz6DT20S1IhZ9rtA8AjEGAhYpSA9TRJPulQ6ye0fxaV3wBRqKFAArYmB7r0msJkNe1bh+w7QDKUIGFCtaCTEqIejzv/dfXX4+v3UrQuoJ4d1mFSYBxqMBCZivzuK49JvW1dl+HPulhBrhHgIXKzlYyW1c+e9W6faD1ewKMTICFjI6qr7mDTIlptVpewHV08VqO161FxRygHAEWKrkTyB7PbRWKjsb+/uvrj7/WIlVfAchPgIVCSlUTexAhxD60Hsvrttf/CnCfAAvcthbQWwfHlmZedoAaBFjIpNZtXlf6akPcXjZKiNU+ADA+88BCYb0Gp6PweeauYnfXwdXT7ntjbNHioX0AIA8VWOhEjZC1Vr3cet9eg/manBegzdz7DFCLCixwWersCGersFeDX472gceyjBg+j9pNVIiBXgiwUEDp3s8cp+VzyjGW3Ovs7uvlrqS2DIepfdKPxwmyQHRaCGAAUS7kainaOojwA+P78+Pnynq5+jyAWlRggb+MNA3Uyjyspx5/RqT1liOAfn9+/KjGAhEJsMCyLOcu4IruTpAs0QNbOwSubcurwV2IBSLSQgAdeQ4Zkap9JaWEpzPVxu/Pjz/+dt738jpuGfyvhNfHY7Yep6UAiEaABYaVEiRTgmyKCD8oXkPmlRAeYTkAjmghgEGMcqo3w00Pbr3v2vN7mFprLbxuPG713z8/fmuWi1H2MaB/KrDAH+GnRQXuznvmPrW9115wZZw1Al9KeD2qNL/+9712gqvjBMhFBRYK+P786P5UbORq45bcc7emvkbLu28dhdez43ned1VigahUYIFuzV4NzB1en5+Xepc1gBYEWOhMj5XRq65W+aKso8Z338r2WhstCVP/eADaEmChYzmqY6MEkQiVwprBea/6mmscUX4IALwSYIH/RAiBqaIE7xbrLHXGgZx62jeA8QmwkEmEi1pyhbqalbcclcOWF1FtKbU/lOp73Xm/5LEA1CLAAmQQIThHGANADQIs0J0olb/ap9VbtA60fD+ALQIsTCxKEFyTegp+lvaB2q0DAJEJsMCyLP1U1yKH7lqEV2B27sQFQaQEyEdQSblbUg8iVk9T1Rz7XmivPHVXtfcC2CPAQkNnq545w+pWKOoppPQcgFNF7nuNMPMGMCcBFhpJDSKjBrMremgfyBnq9L0CrBNgobCtqmmp8PH9+fEzQ2UsSs9uqxBZ4333Ktwz7GNAXC7iAsKEwYe1cBSlD3RZ6qyvGreK3TNDewbQLwEWJhThVHy00JxDrqpk677XI6qvQGtaCKCxs+GkZDWsl9PhUQJd7Upoi/fUOgBEpAILDbz/+vrv78pzl2Wu07oztQ9EWlaAqARYaCB3EIlSkawh6rLmqEy27ns9ek/VVyAKLQTQyHM4qBnKeuuvnLUiGW27AEQiwEIjVwLKKIGt13BWsiKaGtRL3nlN9RXohQALgV0NKlfmgj16r1I3Xjjz+KjB9264O9s6ULoPepQfSsC4BFhopLeQ8P35kRQga9zu9jGeEdzpe825rt0yFuiJi7igkIgB627/6/fnR9JyRa2U5lLjFH7J5+y9htYBoAcqsFBByb7FFu4sy9VKX+tQXOL9r1SY1yrho+1fAEdUYKFjrWYyqOHMRU1X59TN4WqFMveUWVeXX/UV6JEAC4S/A9deOFsLsyWVWFe57sY22o8YgC0CLExir6IZzd2x5g6yuYNhlIvTVF+BXgmwMKleq3VrAW+vIllyOa+EvFytAzmrsPpngd64iAsGdWUu2DW5Tm8fvdbWWM/OP7v2+FzzpmZ4fta+19SpzdaYNgvomQAL7Dobku6GxdT2ga0xHQXZs+MqVcHN9bpXQqzWAaB3Wgggo6hf/lF6Lu++7144fXi0DTzmrF0JaKffd+N9zt7prNg2KLWMAFGpwELn7pxGPvMey5I+G8CN90m60ULKMj9XW1v3eOZuHdh4j79ee43qKzACARYGknqK/GrgLXUDgytS5sDNfFvbq88rHl5f3i9pXbcO9QB3aCEAmlur/L2GsL3AdfXCsYRxXX5uS1dmKFB9BXoiwMLgepn/9e441/pdHwrMC5sU9mpXX1OpvgK9E2CB6koGqBLV2IsXnIUKr6qvwEgEWOjQiblR/6pqtg5SKc60D6zJEWLvVGwjh1cXbgEjcBEXNNRrj+VZR9W/Em0OqVflnyXwAbQnwAKh3K2+vqr9fNVXgPK0EEBDN6Zm2vzn3qq6ES8yu9ErGyq8Pmv9/gA5CbBQydGtT3O8Vg96DlJ7FcuIdztz4RYwKgEWGso9vVPK+z1ECJKvISp3+0BLkX5k9LweAdbogYVGTswkUHgkZR3cfjZc+8Cz1HUfsXVA9RUYmQALwfQeWHu3c1va1dAXPby6cAsYkQALAQitfbYPROx7BZiBAAsFfX9+ZL14q3c9LfPRWI9uEtGK6iswAxdxwSDOhMNaQbLGXa9yujOOCK0DzyKMAaAUARYGtBbEooTEFNHC12vlMrXv9THLRK1178ItYBYCLMCLvQB95qKttTBbQ7QfAAC5CbBAU1EqwynjyDHtV6nlVX0FZiLAAlWcmFO18EjO2Qt/KX2va/8+d4h14RYwGwEWJhPtAq5e3JnvtUaIBZiJAAsTiBqWoozrKIzmuFlBqRCr+grMyDywQBgR2wfO9r2eDaXvv76yLHe0dQdQkgosDOT1qneOna2mlpjv9eoMBS7cAmalAgtkd+W2sGvhu3VV8UrrwNVWgbPLGu3GCQA1qcBCZpErX5GCzl6oe4yz5typR+4Exu/Pj93Am3u7RN4HAXIQYIHwSt3RqnYVM9eFXC7cAmanhQAGFqV6eWTjyv8st8TNEUxzBt215cp1IRfALFRgoaJeAmVpqeuhxOn1s0pUae8sl+orgAAL02gVBHNNEXXldfaekxJMS7cYnJ01woVbAP/SQgDBnalWPv9v6vPOVIWvhKbX0+NXZih4fWyJq/pb2WqVOEv1FZiJAAsB5QiVZ+c0TXG1AvgIsblaKFZOnW++59Z4jtSsdraafxagVwIsBHK22npXjoCXOpat18xxAdOdGzgczQzQQ1hUfQVmI8BCAHdOq5dwJtiuBdCc1dazjtbd0bgihlcXbgH8SYCFwo7CXJS7TqU4M49pyxALwNgEWGgkYqXvir2xp/Sq7v372r2nEbeJ6ivA3wRYqCxiSKrl7PLmXlcplfBc75VDxDEBRCDAQiMCybG1i7NKXMDWY1BUfQVmJsBCA72EpEjurrOz7QutaR0A2OZOXMC0os3+AEAaARYy+/78+Hn+ZyGpvbVtEHm7qL4C7BNgoaJIIWlmUdsGlqXPflyA2gRYyOi1+koMowRB1VeAfwmwUFDkSt9segixWgcA0piFACrpIUCNbu/GBWu3xAUgprefH2c8IQcXb/UrwrZSfQVIpwILFcwSXtdaJnpY9scYH+PPfdOEK2N5EF4B/ibAQgYu3rp2o4Bo4bZVkNUrDXCOFgLIYK99IFpIKyF3AIuyzmq0FmgdADjPLATALSWqh++/vv77a+n78+OPUNl6PAD8S4CFm2ZuH5gl0JUKsaqvANcIsJDZbO0Ds3gNsSXDu/AKsE+ABS6Zpfr6bG8e2bP80AG4ToCFG47mfh1VreWMGOxyhFitAwD3CLBQSMTwlcMsIX3PqNsWoBcCLJBMeP2fqxd2qb4C3CfAwkWzzf0qvP7NFFsAbQiwwKESNyp4Dfm9hv4z41Z9BchDgAV2lbzL1muQffxzr2E2dV31unwAUQiwkNlI4aTlbAM9nZ5P2eZ7y6D6CnCOADuenwx/HJh1+qy7rob7nn4UrO0LmVoHRjuuR1seOMsxcMP/LXkCT08rfsRlWjKPodTyRFm/UcYRWi+hPMo4C4XsnPtdhH24p+Xp8TOix8+2Wpkjynrp5Rhovc4P//4psNCpnle402fXlfzQebz2SNvn7vraXRc9VQr3RAmFKbZaDaJsi4vV19JhovaxPdrywFmOgcxaBthn0634DGr+WrZ9JtJTeH32Ou695Sgdbt9/fS3fnx9X1+Vox/ZoywNn1K5s/yyT7P9RAuxD6RXf8tROTi1P9fR8YBSpvvYa+Nb0uiyPwHj0mLX//+xusH0Ora/vkVh9HenYbvl52/tnFWMY6XgOJ1qAXRa/oI+0DuFTHBh7Xi/gGkWP4fURXFOC595jXkNno/aD1vtVzmO79bIsi88q2mp9DAyfpSIG2AcfPn9rfUA89Lhtiva+LkucnssregivaxXNXOv88TqlgmxC9XWkYzvKsixLn59V9C/SMTCsyAG2RyU/LKMdEL4YBtFDeF2WOj8QSgfZDY7tskZbHmJzPFcSfR7YaDsCf+pl+xSvvvYqV3jt+e5Za16X5856Oqi+9nIMpYq6PFHHBTUMuf9HD7DLMuiKP8k6CGLrBgYjhbezRl72nu4GltmVzxyfU8zOMVBRDwE2l153rOjjHn18qq8ZX6/HEHgnxE5WfY3O+mZmw+3/vQTY4VY8tJSzdYBh+dyFdI6XynoJsHCF6usK4fW8HK0Eg1dfR1seGNFQx2lPAbaXFZ9znDMuc3d6CnIRwmuPbQTLkrbMEW9lyx+m/qyCkfQUYLnnbeNvVNmrr1sXcPUiQngdxdl1uXHXrVxKHte1A99sn1OMIedx4hhIdDfAbq1oKz2Oo+1gG00gWnjtLfw/BAvve8d2zc/fXF/eR59TPqtYk5JD7v7VMsoxUGObvNWowEZY6bOeNkpd7623T256X59EC68zOFhXOT6PRju2ay7PrN8HxFbrGBhm/6/ZQuCD55wWp+7umGnb/Cd6qKsVXq+8T69V2IfX8W8tT+H2gRSt3/9I9PFBaY6BC2r3wNpI9cy6rotUX3vvf70jekivLcD6mPXYfph9+cExsLiIq5Req5EOioH0ELJ7GGOKwWcf6PXzDHrge/ciARb+Z5gPkp76XnsOsR2NPeq+HXVckMoPvEYEWEbig2TpK7w+dBQE/7I39gD9rwBDmiHAXg01vnjmcnp7RzxV3GN4fegpxEbc9o340Qg0MUOAZQ7Fvkh7uYCrVXjNuT6irttUgi1AHQIsDFBt77ny+vr+vYdYAMoTYBnB1KcxRwqvEcaRi/5XgHIE2HKmDlUdETKWcULjFlVdgLEIsPSu6A+F6P2v0cZTwp1lfP/1tbz/+ioS0EcP/QCR/dN6AEG9Pf2vSuq4LldfI4SXUVoHjjzGdyaIPtZNzWWLvh4BRjJ6gBU+xzbt9p0lvD5LvcDr+/Ojq+UC4LzRAyxs6bb3NVJ4rd3CsBZihVWA+eiBpVdTVl8jhdecro4n2nIAUIcAW9aUIasDXVZfRw2vV42yHACcp4WAVz2EuyY/DFpe8S+8/mmU5aish2MbSDP98awCCxtep9BqRXjtj5sYAJQ1coC9Gj5ev3h8EcVyN1ROuT2F1zKsV4A2Rg6wUETN0BL5RgWtxiY0AiDAMpOuqq+ztA5EHx8A8Qiw5YXooxzENOtylvAKAFcIsMwiW/U18mn9Z8IrAKMyjRYA0KvcZ+a6ajULqsTZ0r+2y6gBdppTzSSZ8gPJLVcBGFXtABs9WG4Fnbcl/tgZRKkWha3XFWwBwqpSzezRqBVYINGVYNtLHzAAY6oZYHP8iuj1V8PP0u/YWeYMbDUqtqq/AFxROsA67Q6DmTHMAxDL3QAroNIDFXAAGMiI88AK1QAAA+vpIq7SFbSj1zcTQd+6qMLOdnq+95kRZtteAFH0FGCBSTwHw17CLAD19NJCEL5yBgBAHb0E2BFoP2gv/Db4/vxQcQSAAz20EKi+Mp2tEKvnEgDiB1jhldy6uJhri2ALALED7JWQEf4UMZQg2AKT6rYgMbAq2yRqgK29Q6a+n6m06ErvwbaXfuBexgkwiogB1q8pSjvdRvD9+dFN6EuxF7hGWs6SrCeggq3vqumLaZEC7AzBtev+S+bQe9UWgPFFmEbrbRHqqG/6X69nOU0OQBQtKrDCamx3gl3NbasfGc7p5dgGOHQ3wEb6UBNmoCAtBABEEakHFlK9Pf3vnR8uepIbSemzjdyysBfm33992acAChNgzwcYp67hhr1gGjm0AhBHhIu4ZiP83pO7umV7cIvQDVCfAEvvip2u3TsVrB8UANoRYP+twJ39o42mvYUqbSyLHy8AEYwSYIVK7rD/AEBHRgmwzM1V34WpOqYxAwFAHQIsQKLXIK+tBKANAbYNp6zzu1v5Or1NVCXPE/gAyEGAhR2vp4QFMABoT4CF/1EZX6HS/K+j9gH9rwD1jBBghQ4eqgeI0cPd6MsHQJ/cShb4j8C6znoBiGWECiw8y34xlz5YjmgfAKhLgIWbVOfm40fMfwR3oAkBth29u3HZNoX0GPZ7HPOKqPt01HFBKj/iGhFgx3Xli2GUL5PsHygztBHUCmrvv766DoUTzj4w+vJBS6N871Y3c4B9y/BXenx0oudAxrag23X2L7zZlx8cA0v/AdZG3Hdm/dxdl6MFbhdzMYron5PRxwelOQYu6D3AcizlwBjx4DEnLLesbc9M7QM59s3UY7aXY7vm8oz2Y5sxpH5XKzb9JsDe08uOsLXT5zgYRna4blRhaehniXFs5/oc3Btzb59VPxX+ehx3j2Ouud9FOJ5zqLFNfmYNsFGCZ+0dstVB2Urxi7lW/nvut6SBgtXXUkod2y2WsWWAgCtyHyf2/wSzBtheRPqC3NPLOItYCTaNRnJdj2OGC6b+rIKRCLCw769fv8Eqb1l8f35UbYeI3HpRqfo62j402vLAiIY6Tt9+fn7ulKdbrowo475b3k8ZS/RTCKnrs8a6qva+358ff7zua/CJHNLOyl2hjbpuUsLr78fVvBCrlbPLGH15luXcMkVfnrVlMeYyan3HlTbS/r/803oAdG+oX3QbfpaE5fz+/PgjAL3/+gob1M7aWo4ZWw8yVuDflg6+JE6IvjwzfFbBluH2fwG2D1G/GHo5IIqsv/dfX2+vVdjZjBRsU6uvk+jl2E412vIQU9Tv6iFpIchj1jaC2qcY72y3Yu89UytBDhEr01uBu9LMAyMc289GWZ6Iy/Gsx9PxPY55Wfpvpxlx/5/yIq5ef4lHG3e08ZSWfDCPMCtBSdHC65aK02ZFO5ZGu0At2nigpmH3/xkDbM+i7IhRxnFGsTGvBRshth9BWgeiHFM5+3sjiDIO5hJlv4syjiJ6DbDhS9sFtd4hW79/S5v7nRDbp9RtUmnqtNbHVu73H2154IzW+1/r9y+u1wA7u1Y75vAHxB1CbF8a971uGe3YHm154Iy3pc2+OMX+L8D2q+aB0eogzK34MqSGWEE2piD9uaMd27V/AIzwWcVYZvgRXJ0Am0fLHabkB7Yvg78dtq+khNjfj8s0JM6qfMOCq0Y6tt+WsZYHzqqx/091DLzdm0WLoCJNMTatrTlig1w0NK1OwuuW0Y7t0ZYHzmg5tWT3BFgo6EyI/f34ouOZXefhFYDfBFgobO9uXYJsPcIrwDgEWKjkbDX26XlFxjMT4RVgLAIsVHSlGvvy/KzjGd2ZCrfwCtAPARYa2Auyy5I+Q4FAu014BRiXAAsN5Qqyv1/r9nhGsLfOhFeAMQiwEMBRkF2W8/PGzhhoz14UJ7wC9EmAhUBSguyyXL8Jwqih9mzV9fdzhFeATgmwEFRqmF2WeQPtleD6+3nCK0DHBFgI7kyQXZY8t6iNHGzvTDsmuAKMQYCFjpwNs8uSJ9A+vX+21zojxxRjwivAOARY6NiVQLsseUPtQ65wm/tiNcEVYDwCLAziaphdljKBtqSUsCy4AoxLgIVB3Qm0D1GC7ZnqruAKMD4BFiaRI9C+itSKILgCzEOAhYmVCLU1Ca0AcxJggb9EDrZCKwACLHBK7XArsALwSoAFijh5JzEhFYBk/w+zu/bNhxOJkQAAAABJRU5ErkJggg=="><a class="sample" href="%(home)s">Find your school</a></div>
    <p class="crumb"><a href="%(home)s">Home</a> / North Carolina</p>
    <h1>North Carolina <em>college packing lists</em></h1>
    <p class="lede">Dorm rules at 14 North Carolina colleges, side by side. The same microwave, air fryer or pack of Command strips gets a different answer on each campus.</p>
    <p class="checked">Facts checked against each school's own housing pages on November 26, 2026.</p>
  </div>
</header>

<div class="wrap">
<main>

  <section aria-labelledby="cmp-h">
    <h2 id="cmp-h">Compare the dorm rules</h2>
    <div class="topics" id="topics" role="group" aria-label="Choose a rule to compare">
      <button type="button" id="t-fryer" data-t="fryer">Air fryer</button>
      <button type="button" id="t-micro" data-t="micro">Microwave</button>
      <button type="button" id="t-fridge" data-t="fridge">Mini-fridge</button>
      <button type="button" id="t-raise" data-t="raise">Raising the bed</button>
      <button type="button" id="t-walls" data-t="walls">Hanging things</button>
      <button type="button" id="t-bed" data-t="bed">Bed size</button>
    </div>
    <h3 id="cmp-q" style="font-size:1.1rem;font-weight:700;letter-spacing:0;text-transform:none;color:var(--ink)"></h3>
    <p class="tally" id="tally" role="status" aria-live="polite"></p>
    <ul class="cmp" id="cmp"></ul>
    <p class="note">"Unclear" means the school's published pages do not say, or contradict each other. It does not mean the item is allowed.</p>
  </section>

  <aside class="adslot" aria-label="Advertising space"><span>Ad space</span><small>Empty in this sample. Reserved so the layout does not shift when ads are added.</small></aside>

  <section aria-labelledby="all-h">
    <h2 id="all-h">Every North Carolina packing list</h2>
    <ul class="all">%(links)s</ul>
    <p class="note">Still to come: UNC Asheville, Fayetteville State, UNC School of the Arts, and more of North Carolina's private colleges.</p>
  </section>

  <section class="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">How this page was checked</h2>
    <dl class="trustgrid">
      <div><dt>Last checked</dt><dd>November 26, 2026</dd></div>
      <div><dt>Next check</dt><dd>By May 2027</dd></div>
      <div><dt>Editor</dt><dd>Bryan Somers</dd></div>
    </dl>
    <p class="note">Each answer comes from that school's own housing pages, which are linked from its packing list. Where a school does not say, or its pages disagree, the answer is marked unclear.</p>
    <button type="button" class="fix" id="fix-btn">Report a correction</button>
  </section>

</main>

<footer>
  <p>Pack4College is independent and is not affiliated with or endorsed by any school listed here. Rules change, so confirm with the school's housing office before you buy.</p>
</footer>
</div>

<script>
(function () {
  var DATA = %(data)s;
  var Q = { fryer: "Which North Carolina colleges allow air fryers?", micro: "Which North Carolina colleges allow a microwave in the dorm?",
            fridge: "What size mini-fridge do North Carolina colleges allow?", raise: "Which North Carolina colleges let you loft or raise the bed?",
            walls: "What can you hang things with in North Carolina dorms?", bed: "What size are dorm beds at North Carolina colleges?" };
  var WORD = { y: "Yes", n: "No", l: "With limits", u: "Unclear" };
  var BED = { y: "Stated", l: "Varies", u: "Unclear" };
  var list = document.getElementById("cmp"), tally = document.getElementById("tally"), q = document.getElementById("cmp-q");
  var btns = Array.prototype.slice.call(document.querySelectorAll("#topics button"));
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function show(t) {
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-t") === t ? "true" : "false"); });
    q.textContent = Q[t];
    var words = t === "bed" ? BED : WORD, c = {}, h = "";
    DATA.forEach(function (s) {
      var a = s.a[t]; c[a[0]] = (c[a[0]] || 0) + 1;
      h += '<li><a href="' + s.u + '">' + esc(s.n) + '</a><span class="pill ' + a[0] + '">' + words[a[0]] + '</span><p>' + esc(a[1]) + '</p></li>';
    });
    list.innerHTML = h;
    tally.textContent = ["y", "l", "n", "u"].filter(function (k) { return c[k]; }).map(function (k) { return words[k] + ": " + c[k]; }).join("  ·  ") + "  ·  " + DATA.length + " schools";
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { show(b.getAttribute("data-t")); }); });
  document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
  show("fryer");
})();
</script>
''' % dict(css=CSS, extra=EXTRA, home=HOME, links=links, data=json.dumps(data))
open(D + '/nc-packing-lists.html', 'w').write(page + open(D + '/topbtn.html').read())
open(D + '/chk-nc.js', 'w').write(re.search(r'<script>(.*?)</script>', page, re.S).group(1))
from collections import Counter
for i, t in enumerate(T):
    print(t, dict(Counter(v[i][0] for _, _, _, v in S)))
