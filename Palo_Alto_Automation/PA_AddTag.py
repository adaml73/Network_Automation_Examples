import getpass
from panos.panorama import Panorama,DeviceGroup
from panos.objects import Tag

usr = getpass.getpass(prompt="Username: ")
pwd = getpass.getpass(prompt="password: ")

#using 10.10.100.10 as example pano ip/fqdn
pano = Panorama("10.10.100.10", api_username=usr,api_password=pwd)

tag_name = "Lyngtag"
tag_color = "color1"
comments = "Example tag via api"

new_tag = Tag(
    name = tag_name,
    color = tag_color,
    comments = comments
)

pano.add(new_tag)
new_tag.create()


