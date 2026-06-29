import numpy as np
import netCDF4
from datetime import datetime
import os
import sys
import glob

os.chdir('/mnt/smart/users/jcrespin/GOM/')

def make_frc(rootdir='/mnt/smart/users/jcrespin/GOM/', frc_name='gom_frc_my25.nc'):
    assert os.path.exists(rootdir), ('%s does not exist.' % rootdir)

    path= '/mnt/lustre/users/jcrespin/GOM_outputs/MY25/*his*.nc'
    hisfiles= sorted(glob.glob(path))

    his = netCDF4.MFDataset(hisfiles)
    frc = netCDF4.Dataset(os.path.join(rootdir, frc_name), 'w', format='NETCDF4')
    frc.Description = 'Forcing for MY25 offline simulation'
    frc.Author = 'JC'
    frc.Created = datetime.now().isoformat()
    frc.type = 'ROMS FRC file'
    
    vars = ['swrad','shflux', 'sustr', 'svstr']
    dims= ['eta_rho','xi_rho','eta_u','xi_u','eta_v','xi_v']

    for dim in dims[:]:
        frc.createDimension(dim, (np.size(his.dimensions[dim])))

    nt= (np.size(his['ocean_time']))
    frc.createDimension('ocean_time', nt)
    frc.createVariable('ocean_time', 'd', ('ocean_time',))
    frc['ocean_time'][:]= his['ocean_time'][:]
    frc['ocean_time'].long_name= his['ocean_time'].long_name
    frc['ocean_time'].units= his['ocean_time'].units
    frc['ocean_time'].calendar= his['ocean_time'].calendar
    frc['ocean_time'].field= "time, scalar, series"

    for var in vars[:]:
        frc.createVariable(var, 'f8', (his[var].dimensions))
        frc[var][:] = his[var][:]
        frc[var].long_name = his[var].long_name
        frc[var].units = his[var].units
        frc[var].field = his[var].field
        frc[var].time = his[var].time
        
    frc['shflux'].negative_value = "upward flux, cooling"
    frc['shflux'].positive_value = "downward flux, heating"
    frc['swrad'].negative_value = "upward flux, cooling"
    frc['swrad'].positive_value = "downward flux, heating"
    
    frc.close()
    his.close()
    
if __name__ == '__main__':

    make_frc(rootdir=os.getcwd())
